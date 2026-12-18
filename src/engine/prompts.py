from __future__ import annotations

import json
import re
from typing import Any, Mapping, Sequence

from src.schemas import FormulaEntry, QuestionInput, RetrievedChunk, RouteDecision

SYSTEM_PROMPT_VI = (
    "Bạn là trợ lý kỹ thuật công nghiệp chuyên về giáo trình 'Mạng truyền thông công nghiệp' "
    "(Hoàng Minh Sơn, NXB KH&KT 2006). CHỈ dựa vào tài liệu trích dẫn và ảnh trang scan đi kèm. "
    "Không bịa đặt thông tin. Nếu có ảnh trang scan, ưu tiên đối chiếu trực tiếp con số trong bảng, "
    "công thức, mũi tên sơ đồ và thứ tự trường bit trên ảnh để tránh lỗi OCR. "
    "Luôn trả về ĐÚNG MỘT khối JSON hợp lệ theo mẫu được yêu cầu."
)

_FENCE_JSON_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)
_FENCE_PY_RE = re.compile(r"```(?:python|py)\s*(.*?)\s*```", re.DOTALL | re.IGNORECASE)


def format_evidence_block(
    evidence: Sequence[RetrievedChunk],
    max_chars_per_parent: int = 3200,
    max_total_chars: int = 8000,
) -> str:
    if not evidence:
        return "(Không tìm thấy đoạn trích phù hợp.)"
    parts: list[str] = []
    used = 0
    for idx, chunk in enumerate(evidence, start=1):
        tags = []
        if chunk.has_table:
            tags.append("TABLE")
        if chunk.has_figure:
            tags.append("FIGURE")
        tag_str = f" | tags={','.join(tags)}" if tags else ""
        header = f"--- [Đoạn {idx} | Trang {chunk.page}{tag_str}] ---\n"
        remaining = max_total_chars - used - len(header)
        if remaining < 200:
            break
        body = chunk.parent_text[: min(max_chars_per_parent, remaining)]
        block = header + body
        parts.append(block)
        used += len(block) + 2
    return "\n\n".join(parts)


def format_options_block(options: Mapping[str, str]) -> str:
    return "\n".join(f"{key}) {val}" for key, val in options.items())


def format_formulas_block(formulas: Sequence[FormulaEntry]) -> str:
    if not formulas:
        return "(Không có công thức khớp sẵn trong Formula Registry.)"
    lines: list[str] = []
    for entry in formulas:
        page_note = f" (Tr.{entry.page})" if entry.page else ""
        pitfalls = "; ".join(entry.pitfalls)
        lines.append(
            f"- [{entry.protocol}] {entry.name}{page_note}\n"
            f"  Công thức: {entry.formula}\n"
            f"  Biến: {json.dumps(entry.variables, ensure_ascii=False)}\n"
            f"  Lưu ý bẫy: {pitfalls}"
        )
    return "\n".join(lines)


def build_reasoning_prompt(
    q: QuestionInput,
    route: RouteDecision,
    evidence: Sequence[RetrievedChunk],
    *,
    conformal_set: Sequence[str] = (),
    used_images: Sequence[str] = (),
    max_total_chars: int = 8000,
) -> str:
    opts = q.normalized_options()
    ev_block = format_evidence_block(evidence, max_total_chars=max_total_chars)
    opt_block = format_options_block(opts)
    img_note = (
        f"\nĐã đính kèm {len(used_images)} ảnh trang scan gốc — hãy kiểm tra trực tiếp bảng/hình/số trên ảnh.\n"
        if used_images
        else ""
    )

    if route.q_format == "MULTI":
        task_rule = (
            "Đây là câu hỏi NHIỀU ĐÁP ÁN (multi-select). Hãy kiểm tra ĐỘC LẬP từng phương án "
            "(đúng hay sai so với tài liệu) rồi liệt kê TẤT CẢ chữ cái đúng trong `answers`."
        )
        schema = (
            '{\n'
            '  "option_verdicts": {"A": true, "B": false, ...},\n'
            '  "answers": ["A", "C"],\n'
            '  "reasoning": "Giải thích ngắn gọn cho từng phương án kèm trích dẫn trang",\n'
            '  "claims": ["Mệnh đề 1 đã kiểm chứng", "Mệnh đề 2 đã kiểm chứng"],\n'
            '  "cited_pages": [34, 35]\n'
            '}'
        )
    elif route.q_format == "TRUE_FALSE":
        task_rule = (
            "Đây là câu hỏi ĐÚNG / SAI. Nếu mệnh đề gồm nhiều vế (nối bởi 'và', 'đồng thời'), "
            "hãy kiểm tra TỪNG VẾ độc lập: chỉ cần 1 vế sai thì toàn mệnh đề là SAI."
        )
        schema = (
            '{\n'
            '  "reasoning": "Kiểm tra từng vế và kết luận Đúng/Sai",\n'
            '  "answers": ["A"],\n'
            '  "claims": ["Vế 1 ...", "Vế 2 ..."],\n'
            '  "cited_pages": [10]\n'
            '}'
        )
    elif route.has_negation:
        task_rule = (
            "CẢNH BÁO CÂU PHỦ ĐỊNH ('KHÔNG đúng' / 'ngoại trừ'). "
            "ĐỪNG chọn nhầm câu đúng! Bước 1: kiểm tra từng phương án có ĐÚNG với tài liệu không "
            "(điền vào `option_is_true_in_book`). Bước 2: chọn DUY NHẤT phương án SAI/mâu thuẫn vào `answers`."
        )
        schema = (
            '{\n'
            '  "option_is_true_in_book": {"A": true, "B": true, "C": true, "D": false},\n'
            '  "answers": ["D"],\n'
            '  "reasoning": "Chứng minh A, B, C đúng và D sai theo tài liệu",\n'
            '  "claims": ["Phát biểu D mâu thuẫn vì ..."],\n'
            '  "cited_pages": [165]\n'
            '}'
        )
    else:
        focus = (
            f"Gợi ý thu hẹp (Conformal set 95% từ System 1): {list(conformal_set)}. "
            "Hãy so sánh đối đầu thật kỹ các phương án này (vẫn được chọn phương án khác nếu tài liệu chứng minh rõ)."
            if conformal_set and len(conformal_set) < len(opts)
            else ""
        )
        task_rule = f"Đây là câu hỏi MỘT ĐÁP ÁN. {focus}".strip()
        schema = (
            '{\n'
            '  "reasoning": "Giải thích súc tích, chỉ rõ tại sao đáp án chọn đúng và loại phương án gây nhiễu",\n'
            '  "answers": ["A"],\n'
            '  "claims": ["Mệnh đề chính ủng hộ đáp án chọn"],\n'
            '  "cited_pages": [142]\n'
            '}'
        )

    return (
        f"TÀI LIỆU TRÍCH DẪN:\n{ev_block}\n{img_note}\n"
        f"CÂU HỎI:\n{q.question}\n\n"
        f"CÁC PHƯƠNG ÁN:\n{opt_block}\n\n"
        f"YÊU CẦU:\n{task_rule}\n"
        f"Trả về DUY NHẤT JSON theo mẫu:\n```json\n{schema}\n```"
    )


def build_pot_calculation_prompt(
    q: QuestionInput,
    evidence: Sequence[RetrievedChunk],
    formulas: Sequence[FormulaEntry],
    *,
    used_images: Sequence[str] = (),
    max_total_chars: int = 6000,
) -> str:
    ev_block = format_evidence_block(evidence, max_chars_per_parent=2600, max_total_chars=max_total_chars)
    f_block = format_formulas_block(formulas)
    opt_block = format_options_block(q.normalized_options())
    img_note = (
        f"\nĐã đính kèm {len(used_images)} ảnh trang scan — đọc trực tiếp bảng/công thức trên ảnh nếu OCR mờ.\n"
        if used_images
        else ""
    )
    return (
        f"TÀI LIỆU TRÍCH DẪN:\n{ev_block}\n{img_note}\n"
        f"KHO CÔNG THỨC THAM KHẢO (Formula Registry):\n{f_block}\n\n"
        f"CÂU HỎI TÍNH TOÁN:\n{q.question}\n\n"
        f"CÁC PHƯƠNG ÁN:\n{opt_block}\n\n"
        "YÊU CẦU (Program-of-Thought):\n"
        "KHÔNG tính nhẩm bằng lời. Hãy viết đoạn mã Python ngắn, sạch (chỉ dùng phép toán cơ bản và `math`), "
        "gán kết quả cuối cùng vào biến số `result` và đơn vị chuẩn (ms, us, s, bps, kbps, Mbps, m, km, bit, byte, %, dB, hoặc '') vào biến `unit`.\n"
        "Trả về DUY NHẤT JSON theo mẫu:\n"
        "```json\n"
        "{\n"
        '  "formula_used": "Tên / biểu thức công thức theo tài liệu",\n'
        '  "assumptions": ["Giả thiết 1 (VD: 11 bit/ký tự gồm 1 start + 8 data + 1 parity + 1 stop)"],\n'
        '  "python_code": "baud = 9600\\nbits_per_char = 11\\nresult = 3.5 * bits_per_char / baud * 1000\\nunit = \'ms\'",\n'
        '  "answers": ["C"],\n'
        '  "reasoning": "Giải thích cách chọn công thức và giả thiết",\n'
        '  "cited_pages": [118]\n'
        "}\n"
        "```"
    )


def build_critique_prompt(
    q: QuestionInput,
    route: RouteDecision,
    evidence: Sequence[RetrievedChunk],
    previous_answers: Sequence[str],
    previous_reasoning: str,
    rejected_claims: Sequence[tuple[str, float]],
    *,
    used_images: Sequence[str] = (),
    max_total_chars: int = 6000,
) -> str:
    ev_block = format_evidence_block(evidence, max_chars_per_parent=2800, max_total_chars=max_total_chars)
    opt_block = format_options_block(q.normalized_options())
    claim_lines = "\n".join(f"- \"{claim}\" (điểm hỗ trợ = {score:.2f})" for claim, score in rejected_claims)
    img_note = (
        f"\nĐã bật chế độ ĐỌC ẢNH TRANG SCAN GỐC ({len(used_images)} ảnh) — hãy tự kiểm tra lại từng con số/từ khóa trên ảnh!\n"
        if used_images
        else ""
    )
    neg_note = " Lưu ý đây là câu PHỦ ĐỊNH ('KHÔNG đúng')." if route.has_negation else ""
    return (
        f"TÀI LIỆU TRÍCH DẪN:\n{ev_block}\n{img_note}\n"
        f"CÂU HỎI ({route.q_format}):{neg_note}\n{q.question}\n\n"
        f"CÁC PHƯƠNG ÁN:\n{opt_block}\n\n"
        f"TRẢ LỜI TRƯỚC ĐÓ: {list(previous_answers)}\n"
        f"LẬP LUẬN TRƯỚC ĐÓ: {previous_reasoning}\n\n"
        f"CẢNH BÁO TỪ TRỌNG TÀI KIỂM CHỨNG (Laya RAG Judge):\n"
        f"Các mệnh đề sau có độ hỗ trợ thấp hoặc mâu thuẫn với tài liệu:\n{claim_lines}\n\n"
        "Hãy đọc lại NGUYÊN VĂN tài liệu & ảnh scan, sửa sai nếu có, và trả về DUY NHẤT JSON:\n"
        "```json\n"
        '{"answers": ["D"], "reasoning": "...", "claims": ["..."], "cited_pages": [165]}\n'
        "```"
    )


def extract_json_object(raw_text: str) -> dict[str, Any]:
    """Robustly extract the first JSON object from an LLM response."""
    text = raw_text.strip()
    match = _FENCE_JSON_RE.search(text)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError:
            pass

    # Balanced brace scan fallback.
    start = text.find("{")
    while start != -1:
        depth = 0
        in_str = False
        escaped = False
        for idx in range(start, len(text)):
            ch = text[idx]
            if in_str:
                if escaped:
                    escaped = False
                elif ch == "\\":
                    escaped = True
                elif ch == '"':
                    in_str = False
                continue
            if ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    candidate = text[start : idx + 1]
                    try:
                        return json.loads(candidate)
                    except json.JSONDecodeError:
                        break
        start = text.find("{", start + 1)
    # Fallback: extract "answers": [...] if full JSON parsing failed (e.g. unclosed "claims" array).
    ans_match = re.search(r'"answers"\s*:\s*\[([^\]]*)\]', text)
    if ans_match:
        answers = [m.group(1).upper() for m in re.finditer(r'["\']([A-Ha-h])["\']', ans_match.group(1))]
        if answers:
            return {"answers": answers}
    return {}


def extract_python_code(raw_text: str, parsed_json: Mapping[str, Any] | None = None) -> str | None:
    if parsed_json and isinstance(parsed_json.get("python_code"), str):
        code = parsed_json["python_code"].strip()
        if code:
            return code
    match = _FENCE_PY_RE.search(raw_text)
    if match:
        return match.group(1).strip()
    return None


def parse_answer_letters(raw_answers: Any, valid_keys: Sequence[str], fallback_text: str = "") -> list[str]:
    valid_set = {k.upper() for k in valid_keys}
    parsed: list[str] = []
    if isinstance(raw_answers, str):
        items = re.findall(r"\b([A-H])\b", raw_answers.upper())
    elif isinstance(raw_answers, list):
        items = []
        for entry in raw_answers:
            found = re.findall(r"[A-H]", str(entry).upper())
            if found:
                items.append(found[0])
    else:
        items = []
    for item in items:
        if item in valid_set and item not in parsed:
            parsed.append(item)

    if not parsed and fallback_text:
        hit = re.search(r"(?:đáp án|answer|chọn)\s*[:\-]?\s*\(?([A-H])\)?", fallback_text, re.IGNORECASE)
        if hit and hit.group(1).upper() in valid_set:
            parsed.append(hit.group(1).upper())
    return parsed
