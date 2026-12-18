#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="288"
SKILL_SLUG="mfg-fire-safety-pccc-facility"
REPO_URL="https://github.com/vbc-official/mfg-fire-safety-pccc-facility.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin pháp lý và quy mô cơ sở" "Diện tích nhà xưởng/kho, số tầng, ngành nghề sản xuất, hồ sơ thẩm duyệt thiết kế và văn bản nghiệm thu về PCCC (nếu thuộc diện)."
  printf '  - %s: %s\n' "Bản vẽ mặt bằng và lối thoát nạn" "Vị trí các cửa thoát hiểm, cầu thang, đèn Exit, đèn chiếu sáng sự cố, điểm tập kết an toàn bên ngoài."
  printf '  - %s: %s\n' "Danh mục phương tiện PCCC hiện có" "Số lượng bình chữa cháy xách tay (bột, CO2), họng nước vách tường, hệ thống Sprinkler, tủ báo cháy trung tâm, máy bơm chữa cháy."
  printf '  - %s: %s\n' "Danh sách Đội PCCC cơ sở" "Quyết định thành lập đội PCCC cơ sở và danh sách nhân sự đã được huấn luyện nghiệp vụ PCCC."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ hồ sơ pháp lý PCCC & CNCH (Nội quy, Quyết định thành lập Đội PCCC, Bảo hiểm cháy nổ bắt buộc, Hồ sơ thẩm duyệt/nghiệm thu nếu có)."
  printf '%s\n' "2. [ ] Phương án chữa cháy và Phương án cứu nạn cứu hộ cơ sở kèm sơ đồ thoát nạn dán tại các khu vực xưởng."
  printf '%s\n' "3. [ ] Bảng kiểm tra bình chữa cháy, máy bơm, hệ thống báo cháy hàng tháng và Nhật ký chạy thử bơm định kỳ."
  printf '%s\n' "4. [ ] Biên bản, hình ảnh diễn tập PCCC & thoát nạn hằng năm và Quy trình cấp phép hàn cắt (Hot Work Permit)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
