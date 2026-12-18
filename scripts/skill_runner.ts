import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
