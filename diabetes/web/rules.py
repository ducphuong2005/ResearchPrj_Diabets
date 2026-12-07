"""
Rule-Based Recommendation Engine (Non-ML Component)
----------------------------------------------------
This module is activated immediately after the BiLSTM model produces a prediction.
It analyzes the ORIGINAL (unscaled) patient input values alongside the prediction
result (high/low risk) to generate personalized clinical recommendations.

Rules are derived from established clinical guidelines (ADA, WHO).
All 8 features from the PIMA/Type-2 dataset are covered.
"""

# ─── Clinical Thresholds (per ADA / WHO Guidelines) ───────────────────────────
GLUCOSE_HIGH       = 126.0   # Fasting glucose ≥ 126 mg/dL → Diabetic range (ADA)
GLUCOSE_ELEVATED   = 100.0   # 100-125 mg/dL → Pre-diabetic range
GLUCOSE_NORMAL     = 70.0    # < 70 mg/dL → Hypoglycemia risk

BMI_OBESE          = 30.0    # BMI ≥ 30 → Obese
BMI_OVERWEIGHT     = 25.0    # 25 ≤ BMI < 30 → Overweight
BMI_UNDERWEIGHT    = 18.5    # BMI < 18.5 → Underweight

BP_HIGH            = 90.0    # Diastolic BP ≥ 90 mm Hg → Stage 2 Hypertension
BP_ELEVATED        = 80.0    # 80-89 mm Hg → Stage 1 Hypertension

INSULIN_HIGH       = 166.0   # > 166 mu U/ml after 2hr OGTT → abnormal
INSULIN_LOW        = 16.0    # < 16 mu U/ml → very low

SKIN_THICK_HIGH    = 35.0    # > 35 mm → associated with higher adiposity

DPF_HIGH           = 0.5     # DPF > 0.5 → significant family history risk

AGE_RISK_1         = 45      # Age ≥ 45 → screening recommended (ADA)
AGE_RISK_2         = 65      # Age ≥ 65 → heightened risk


def generate_recommendations(features: dict, c_pred: int, prob: float) -> list:
    """
    Generate personalized recommendations based on patient features and model output.

    Args:
        features (dict): Original (unscaled) patient input values keyed by feature name.
        c_pred   (int):  BiLSTM prediction — 1 = High Risk, 0 = Low Risk.
        prob     (float): Predicted probability from the model (0.0 – 1.0).

    Returns:
        list[dict]: Ordered list of recommendation cards, each with
                    {'type': str, 'title': str, 'message': str}.
                    Types: 'critical' | 'warning' | 'info' | 'success'
    """
    recs = []

    # ── BLOCK 1: Primary prediction-based recommendation ──────────────────────
    if c_pred == 1:
        recs.append({
            'type': 'critical',
            'title': '⚠️ Nguy cơ cao — Cần hành động ngay',
            'message': (
                f'Mô hình BiLSTM dự đoán bạn có nguy cơ CAO mắc bệnh tiểu đường '
                f'(Xác suất: {prob:.1%}). '
                'Vui lòng đặt lịch hẹn với bác sĩ chuyên khoa Nội tiết — Đái tháo đường ngay lập tức. '
                'Yêu cầu thực hiện các xét nghiệm chuyên sâu: HbA1c, đường huyết lúc đói (FPG) '
                'và nghiệm pháp dung nạp glucose (OGTT).'
            )
        })
    else:
        recs.append({
            'type': 'success',
            'title': '✅ Nguy cơ thấp — Tiếp tục duy trì lối sống lành mạnh',
            'message': (
                f'Mô hình BiLSTM dự đoán bạn có nguy cơ THẤP mắc bệnh tiểu đường '
                f'(Xác suất: {prob:.1%}). '
                'Tuy nhiên, phòng bệnh hơn chữa bệnh — hãy xem các khuyến nghị cá nhân hóa bên dưới '
                'dựa trên các chỉ số cụ thể của bạn.'
            )
        })

    # ── BLOCK 2: Glucose ───────────────────────────────────────────────────────
    glucose = float(features.get('Glucose', 0))
    if glucose > 0:  # 0 means value was missing/not entered
        if glucose >= GLUCOSE_HIGH:
            recs.append({
                'type': 'critical',
                'title': '🩸 Đường huyết rất cao (Diabetic Range)',
                'message': (
                    f'Glucose của bạn là {glucose:.0f} mg/dL — nằm trong ngưỡng chẩn đoán đái tháo đường (≥126 mg/dL). '
                    'Hạn chế hoàn toàn đường tinh luyện, nước ngọt, bánh kẹo và tinh bột trắng. '
                    'Ưu tiên thực phẩm có chỉ số đường huyết thấp (GI thấp): gạo lứt, yến mạch, rau xanh. '
                    'Chia nhỏ bữa ăn thành 5-6 bữa/ngày và theo dõi đường huyết tại nhà.'
                )
            })
        elif glucose >= GLUCOSE_ELEVATED:
            recs.append({
                'type': 'warning',
                'title': '🩸 Đường huyết cao nhẹ (Pre-diabetic Range)',
                'message': (
                    f'Glucose của bạn là {glucose:.0f} mg/dL — ở mức tiền tiểu đường (100-125 mg/dL). '
                    'Giảm lượng carbohydrate tinh chế trong chế độ ăn, tăng cường chất xơ từ rau củ quả. '
                    'Tập thể dục 30 phút/ngày, 5 ngày/tuần có thể làm giảm đáng kể nguy cơ tiến triển thành đái tháo đường.'
                )
            })
        elif glucose < GLUCOSE_NORMAL:
            recs.append({
                'type': 'warning',
                'title': '🩸 Đường huyết thấp (Nguy cơ hạ đường huyết)',
                'message': (
                    f'Glucose của bạn là {glucose:.0f} mg/dL — dưới ngưỡng bình thường (<70 mg/dL). '
                    'Ăn đều đặn và không bỏ bữa. Nếu triệu chứng chóng mặt, toát mồ hôi xuất hiện, '
                    'hãy dùng một lượng nhỏ đường ngay lập tức và tham khảo bác sĩ.'
                )
            })

    # ── BLOCK 3: BMI ───────────────────────────────────────────────────────────
    bmi = float(features.get('BMI', 0))
    if bmi > 0:
        if bmi >= BMI_OBESE:
            recs.append({
                'type': 'warning',
                'title': '⚖️ Béo phì (BMI ≥ 30)',
                'message': (
                    f'BMI của bạn là {bmi:.1f} kg/m² — thuộc nhóm béo phì. '
                    'Béo phì là yếu tố nguy cơ độc lập hàng đầu của đái tháo đường type 2. '
                    'Mục tiêu: giảm 5-10% trọng lượng cơ thể trong 6-12 tháng thông qua chế độ ăn thâm hụt 500 kcal/ngày '
                    'kết hợp tập luyện aerobic (đi bộ nhanh, bơi lội, đạp xe). '
                    'Nên tham khảo chuyên gia dinh dưỡng để lập kế hoạch cá nhân hóa.'
                )
            })
        elif bmi >= BMI_OVERWEIGHT:
            recs.append({
                'type': 'info',
                'title': '⚖️ Thừa cân (BMI 25-29.9)',
                'message': (
                    f'BMI của bạn là {bmi:.1f} kg/m² — thuộc nhóm thừa cân. '
                    'Tăng cường hoạt động thể chất hàng ngày (ít nhất 150 phút/tuần với cường độ vừa phải). '
                    'Kiểm soát khẩu phần ăn, ưu tiên protein nạc và rau xanh để giảm cân từ từ, bền vững.'
                )
            })
        elif bmi < BMI_UNDERWEIGHT:
            recs.append({
                'type': 'info',
                'title': '⚖️ Thiếu cân (BMI < 18.5)',
                'message': (
                    f'BMI của bạn là {bmi:.1f} kg/m² — dưới ngưỡng bình thường. '
                    'Cần tăng cường dinh dưỡng với thực phẩm giàu protein và chất béo lành mạnh (hạt, bơ, dầu olive). '
                    'Tham khảo bác sĩ để loại trừ các nguyên nhân bệnh lý.'
                )
            })

    # ── BLOCK 4: Blood Pressure ────────────────────────────────────────────────
    bp = float(features.get('BloodPressure', 0))
    if bp > 0:
        if bp >= BP_HIGH:
            recs.append({
                'type': 'warning',
                'title': '🫀 Huyết áp tâm trương cao (≥ 90 mm Hg)',
                'message': (
                    f'Huyết áp tâm trương của bạn là {bp:.0f} mm Hg — ở mức cao (Stage 2 Hypertension). '
                    'Giảm lượng muối ăn vào (< 5g/ngày), hạn chế thực phẩm chế biến sẵn và đồ hộp. '
                    'Kết hợp tăng kali (chuối, khoai tây, rau lá xanh) và tập thể dục đều đặn để hạ huyết áp tự nhiên. '
                    'Cân nhắc đo huyết áp tại nhà hàng ngày.'
                )
            })
        elif bp >= BP_ELEVATED:
            recs.append({
                'type': 'info',
                'title': '🫀 Huyết áp tâm trương hơi cao (80-89 mm Hg)',
                'message': (
                    f'Huyết áp tâm trương của bạn là {bp:.0f} mm Hg — ở mức Stage 1 Hypertension. '
                    'Áp dụng chế độ ăn DASH (Dietary Approaches to Stop Hypertension): nhiều trái cây, rau xanh, '
                    'ít chất béo bão hòa và muối. Hạn chế căng thẳng và cồn.'
                )
            })

    # ── BLOCK 5: Insulin ───────────────────────────────────────────────────────
    insulin = float(features.get('Insulin', 0))
    if insulin > 0:
        if insulin > INSULIN_HIGH:
            recs.append({
                'type': 'warning',
                'title': '💉 Insulin cao bất thường',
                'message': (
                    f'Mức insulin 2 giờ sau xét nghiệm của bạn là {insulin:.0f} mu U/ml — trên ngưỡng bình thường (>166). '
                    'Insulin cao có thể là dấu hiệu của kháng insulin, tiền thân của đái tháo đường type 2. '
                    'Tăng cường tập thể dục (đặc biệt bài tập kháng lực), giảm tinh bột và đường trong chế độ ăn.'
                )
            })
        elif insulin < INSULIN_LOW and insulin > 0:
            recs.append({
                'type': 'info',
                'title': '💉 Insulin thấp',
                'message': (
                    f'Mức insulin của bạn là {insulin:.0f} mu U/ml — khá thấp. '
                    'Đây có thể là dấu hiệu của rối loạn tiết insulin. Nên thực hiện các xét nghiệm bổ sung '
                    'để đánh giá chức năng tuyến tụy.'
                )
            })

    # ── BLOCK 6: Skin Thickness ────────────────────────────────────────────────
    skin = float(features.get('SkinThickness', 0))
    if skin > SKIN_THICK_HIGH:
        recs.append({
            'type': 'info',
            'title': '📏 Độ dày nếp da cao',
            'message': (
                f'Độ dày nếp gấp da cơ tam đầu của bạn là {skin:.0f} mm — cao hơn bình thường (>35 mm). '
                'Chỉ số này phản ánh lượng mỡ dưới da, liên quan đến tỷ lệ mỡ cơ thể tổng thể. '
                'Kết hợp tập luyện kháng lực (weight training) để cải thiện thành phần cơ thể.'
            )
        })

    # ── BLOCK 7: Diabetes Pedigree Function & Age ─────────────────────────────
    dpf = float(features.get('DiabetesPedigreeFunction', 0))
    age = float(features.get('Age', 0))

    if dpf > DPF_HIGH:
        recs.append({
            'type': 'info',
            'title': '🧬 Tiền sử gia đình đáng kể',
            'message': (
                f'Chỉ số Diabetes Pedigree Function của bạn là {dpf:.3f} — cho thấy tiền sử gia đình đáng kể. '
                'Yếu tố di truyền làm tăng nguy cơ mắc bệnh, do đó cần kiểm tra đường huyết định kỳ mỗi 6 tháng '
                'ngay cả khi không có triệu chứng. Thông báo cho các thành viên gia đình để cùng tầm soát.'
            )
        })

    if age >= AGE_RISK_2:
        recs.append({
            'type': 'info',
            'title': f'🎂 Tuổi cao ({age:.0f} tuổi) — Tầm soát tích cực',
            'message': (
                f'Ở độ tuổi {age:.0f}, nguy cơ mắc bệnh tiểu đường type 2 tăng đáng kể. '
                'ADA khuyến nghị kiểm tra đường huyết hàng năm và duy trì lối sống năng động. '
                'Ưu tiên bài tập tác động thấp như đi bộ, bơi lội, yoga để bảo vệ khớp.'
            )
        })
    elif age >= AGE_RISK_1:
        recs.append({
            'type': 'info',
            'title': f'🎂 Tuổi trung niên ({age:.0f} tuổi) — Bắt đầu tầm soát định kỳ',
            'message': (
                f'ADA khuyến nghị tầm soát đái tháo đường cho mọi người từ {AGE_RISK_1} tuổi trở lên. '
                'Kiểm tra đường huyết lúc đói 1-2 năm/lần. '
                'Duy trì cân nặng khỏe mạnh và tập thể dục đều đặn là biện pháp phòng ngừa hiệu quả nhất.'
            )
        })

    # ── BLOCK 8: Pregnancies (relevant for PIMA dataset context) ──────────────
    pregnancies = float(features.get('Pregnancies', 0))
    if pregnancies >= 5:
        recs.append({
            'type': 'info',
            'title': '🤰 Số lần mang thai nhiều',
            'message': (
                f'Bạn có {pregnancies:.0f} lần mang thai — số lần mang thai nhiều có liên quan đến tăng nguy cơ '
                'đái tháo đường thai kỳ và đái tháo đường type 2 về sau. '
                'Theo dõi đường huyết định kỳ và duy trì cân nặng hợp lý là rất quan trọng.'
            )
        })

    # ── BLOCK 9: Healthy lifestyle default (if no specific warnings) ───────────
    if len(recs) == 1:
        recs.append({
            'type': 'success',
            'title': '🌿 Tất cả chỉ số trong ngưỡng tốt!',
            'message': (
                'Các chỉ số của bạn đang trong phạm vi bình thường. '
                'Tiếp tục duy trì: chế độ ăn cân bằng đa dạng, tập thể dục ≥150 phút/tuần, '
                'ngủ đủ 7-9 giờ/đêm, kiểm soát căng thẳng và uống đủ nước (2-2.5 lít/ngày). '
                'Tái khám định kỳ mỗi năm một lần để theo dõi sức khỏe tổng quát.'
            )
        })

    return recs
