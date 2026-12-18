#!/usr/bin/env python3
"""Python runner and input validator for mfg-fire-safety-pccc-facility."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "288",
  "slug": "mfg-fire-safety-pccc-facility",
  "title": "Hoàn thiện hồ sơ Phòng cháy chữa cháy (PCCC) và phương án thoát nạn cơ sở",
  "description": "Rà soát và hoàn thiện bộ hồ sơ quản lý Phòng cháy chữa cháy (PCCC) và Cứu nạn cứu hộ (CNCH) tại nhà máy, kiểm tra hệ thống báo cháy/chữa cháy, lập phương án thoát nạn và tổ chức thực tập định kỳ.",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin pháp lý và quy mô cơ sở",
      "detail": "Diện tích nhà xưởng/kho, số tầng, ngành nghề sản xuất, hồ sơ thẩm duyệt thiết kế và văn bản nghiệm thu về PCCC (nếu thuộc diện)."
    },
    {
      "field": "Bản vẽ mặt bằng và lối thoát nạn",
      "detail": "Vị trí các cửa thoát hiểm, cầu thang, đèn Exit, đèn chiếu sáng sự cố, điểm tập kết an toàn bên ngoài."
    },
    {
      "field": "Danh mục phương tiện PCCC hiện có",
      "detail": "Số lượng bình chữa cháy xách tay (bột, CO2), họng nước vách tường, hệ thống Sprinkler, tủ báo cháy trung tâm, máy bơm chữa cháy."
    },
    {
      "field": "Danh sách Đội PCCC cơ sở",
      "detail": "Quyết định thành lập đội PCCC cơ sở và danh sách nhân sự đã được huấn luyện nghiệp vụ PCCC."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Lập và chuẩn hóa Sổ theo dõi công tác PCCC & CNCH cơ sở",
      "actions": [
        "Tập hợp các văn bản pháp lý cốt lõi: Quyết định ban hành Nội quy PCCC, Quyết định thành lập Đội PCCC cơ sở, Giấy chứng nhận thẩm duyệt & nghiệm thu PCCC (nếu có), Giấy chứng nhận bảo hiểm cháy nổ bắt buộc.",
        "Lập Sổ theo dõi công tác tuyên truyền, huấn luyện nghiệp vụ và Sổ theo dõi kiểm tra phương tiện PCCC định kỳ hàng tháng."
      ]
    },
    {
      "stepTitle": "Xây dựng Phương án chữa cháy và Phương án cứu nạn cứu hộ",
      "actions": [
        "Soạn thảo Phương án chữa cháy của cơ sở (theo mẫu quy định tại Nghị định 50/2024/NĐ-CP) kèm sơ đồ mặt bằng chỉ rõ nguồn nước, lối thoát nạn, khu vực chứa chất dễ cháy.",
        "Phân công nhiệm vụ cụ thể cho từng tổ trong Đội PCCC cơ sở khi có cháy (Tổ thông tin báo động, Tổ cắt điện, Tổ chữa cháy ban đầu, Tổ hướng dẫn thoát nạn và sơ cứu)."
      ]
    },
    {
      "stepTitle": "Kiểm tra điều kiện an toàn thoát nạn và hệ thống kỹ thuật tại hiện trường",
      "actions": [
        "Kiểm tra đảm bảo 100% cửa thoát hiểm mở theo chiều thoát nạn, không khóa chốt, không bị hàng hóa hoặc pallet che chắn; đèn Exit và đèn sự cố hoạt động khi cúp điện.",
        "Kiểm tra áp suất kim đồng hồ bình bột, cân trọng lượng bình CO2, chạy thử máy bơm chữa cháy (điện & diesel) hàng tuần/tháng."
      ]
    },
    {
      "stepTitle": "Tổ chức huấn luyện nghiệp vụ và diễn tập phương án PCCC định kỳ",
      "actions": [
        "Đảm bảo đội viên PCCC cơ sở được huấn luyện và cấp chứng nhận huấn luyện nghiệp vụ PCCC & CNCH còn hiệu lực.",
        "Tổ chức thực tập phương án chữa cháy và thoát nạn toàn nhà máy ít nhất 1 lần/năm (bấm giờ thoát nạn đến điểm tập kết, điểm danh nhân sự) và lập biên bản rút kinh nghiệm."
      ]
    },
    {
      "stepTitle": "Kiểm soát các nguồn gây cháy tại xưởng (Hot Work & Điện)",
      "actions": [
        "Áp dụng quy trình Cấp phép làm việc phát sinh nhiệt (Hot Work Permit) cho công tác hàn cắt, mài kim loại tại xưởng.",
        "Kiểm tra định kỳ tủ điện công nghiệp (vệ sinh bụi, chụp ảnh nhiệt phát hiện điểm phát nóng) và khoảng cách an toàn hàng hóa đến đèn/tủ điện."
      ]
    }
  ],
  "rules": [
    "Khoảng cách an toàn xếp hàng trong kho: Cách tường/vách tối thiểu 0.5m, cách đầu phun Sprinkler tối thiểu 0.5m - 0.6m, không xếp hàng che khuất bình chữa cháy và tủ điện.",
    "Kiểm tra bình chữa cháy định kỳ hàng tháng: Kim đồng hồ phải nằm ở vạch xanh (bình bột), tem kiểm tra/bảo dưỡng còn hạn, vòi loa không nứt gãy.",
    "Mỗi cơ sở phải tổ chức thực tập phương án chữa cháy ít nhất 1 lần/năm và báo cáo kết quả tự kiểm tra an toàn PCCC theo định kỳ 6 tháng."
  ],
  "pitfalls": [
    "Khóa trái cửa thoát hiểm bằng ổ khóa hoặc chất pallet hàng hóa chặn ngay trước cửa thoát nạn và họng nước vách tường.",
    "Đèn Exit và đèn chiếu sáng sự cố bị hỏng pin lưu điện nên tắt ngúm khi thử ngắt cầu dao tổng.",
    "Bình chữa cháy hết hạn nạp sạc hoặc đặt dưới sàn không có giá đỡ, không có bảng tiêu lệnh/hướng dẫn sử dụng."
  ],
  "checklist": [
    "Bộ hồ sơ pháp lý PCCC & CNCH (Nội quy, Quyết định thành lập Đội PCCC, Bảo hiểm cháy nổ bắt buộc, Hồ sơ thẩm duyệt/nghiệm thu nếu có).",
    "Phương án chữa cháy và Phương án cứu nạn cứu hộ cơ sở kèm sơ đồ thoát nạn dán tại các khu vực xưởng.",
    "Bảng kiểm tra bình chữa cháy, máy bơm, hệ thống báo cháy hàng tháng và Nhật ký chạy thử bơm định kỳ.",
    "Biên bản, hình ảnh diễn tập PCCC & thoát nạn hằng năm và Quy trình cấp phép hàn cắt (Hot Work Permit)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
