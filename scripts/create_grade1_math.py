"""Script to create a Grade 1 Math PDF document."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
from reportlab.lib import colors

def create_grade1_math_pdf():
    doc = SimpleDocTemplate(
        "data/files/grade1_math.pdf",
        pagesize=letter,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1  # Center
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        spaceBefore=12
    )
    
    story = []
    
    # Title
    story.append(Paragraph("Toán Học Lớp 1", title_style))
    story.append(Paragraph("Hướng Dẫn Học Tập Cơ Bản", styles['Heading3']))
    story.append(Spacer(1, 0.3*inch))
    
    # Introduction
    story.append(Paragraph("Giới Thiệu", heading_style))
    story.append(Paragraph(
        "Toán học lớp 1 là nền tảng quan trọng giúp các em học sinh làm quen với số học và "
        "phát triển tư duy logic. Tài liệu này cung cấp các kiến thức cơ bản về số đếm, phép "
        "cộng, phép trừ và các khái niệm toán học đầu tiên.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Counting Numbers
    story.append(Paragraph("1. Đếm Số Từ 1 Đến 20", heading_style))
    story.append(Paragraph(
        "Học sinh lớp 1 bắt đầu với việc học đếm số từ 1 đến 20. Đây là kỹ năng nền tảng "
        "quan trọng nhất trong toán học.",
        styles['BodyText']
    ))
    
    # Number table
    data = [
        ['1 - Một', '2 - Hai', '3 - Ba', '4 - Bốn', '5 - Năm'],
        ['6 - Sáu', '7 - Bảy', '8 - Tám', '9 - Chín', '10 - Mười'],
        ['11 - Mười một', '12 - Mười hai', '13 - Mười ba', '14 - Mười bốn', '15 - Mười lăm'],
        ['16 - Mười sáu', '17 - Mười bảy', '18 - Mười tám', '19 - Mười chín', '20 - Hai mươi']
    ]
    
    t = Table(data, colWidths=[1.8*inch]*5)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.lightblue),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    story.append(t)
    story.append(Spacer(1, 0.2*inch))
    
    # Addition
    story.append(Paragraph("2. Phép Cộng", heading_style))
    story.append(Paragraph(
        "Phép cộng là việc gộp hai hay nhiều số lại với nhau. Ký hiệu phép cộng là dấu cộng (+).",
        styles['BodyText']
    ))
    story.append(Paragraph(
        "<b>Ví dụ:</b>",
        styles['BodyText']
    ))
    story.append(Paragraph("• 2 + 3 = 5 (Hai cộng ba bằng năm)", styles['BodyText']))
    story.append(Paragraph("• 5 + 4 = 9 (Năm cộng bốn bằng chín)", styles['BodyText']))
    story.append(Paragraph("• 7 + 2 = 9 (Bảy cộng hai bằng chín)", styles['BodyText']))
    story.append(Paragraph("• 10 + 5 = 15 (Mười cộng năm bằng mười lăm)", styles['BodyText']))
    story.append(Spacer(1, 0.2*inch))
    
    # Subtraction
    story.append(Paragraph("3. Phép Trừ", heading_style))
    story.append(Paragraph(
        "Phép trừ là việc lấy đi một số từ một số khác. Ký hiệu phép trừ là dấu trừ (-).",
        styles['BodyText']
    ))
    story.append(Paragraph(
        "<b>Ví dụ:</b>",
        styles['BodyText']
    ))
    story.append(Paragraph("• 5 - 2 = 3 (Năm trừ hai bằng ba)", styles['BodyText']))
    story.append(Paragraph("• 10 - 4 = 6 (Mười trừ bốn bằng sáu)", styles['BodyText']))
    story.append(Paragraph("• 8 - 3 = 5 (Tám trừ ba bằng năm)", styles['BodyText']))
    story.append(Paragraph("• 15 - 7 = 8 (Mười lăm trừ bảy bằng tám)", styles['BodyText']))
    story.append(Spacer(1, 0.2*inch))
    
    # Comparison
    story.append(Paragraph("4. So Sánh Các Số", heading_style))
    story.append(Paragraph(
        "Học sinh cần biết cách so sánh các số để biết số nào lớn hơn, số nào nhỏ hơn, "
        "hoặc hai số có bằng nhau không.",
        styles['BodyText']
    ))
    story.append(Paragraph(
        "<b>Ký hiệu:</b>",
        styles['BodyText']
    ))
    story.append(Paragraph("• > nghĩa là 'lớn hơn'", styles['BodyText']))
    story.append(Paragraph("• < nghĩa là 'nhỏ hơn'", styles['BodyText']))
    story.append(Paragraph("• = nghĩa là 'bằng'", styles['BodyText']))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(
        "<b>Ví dụ:</b>",
        styles['BodyText']
    ))
    story.append(Paragraph("• 7 > 3 (Bảy lớn hơn ba)", styles['BodyText']))
    story.append(Paragraph("• 2 < 9 (Hai nhỏ hơn chín)", styles['BodyText']))
    story.append(Paragraph("• 5 = 5 (Năm bằng năm)", styles['BodyText']))
    story.append(Spacer(1, 0.2*inch))
    
    # Shapes
    story.append(Paragraph("5. Các Hình Học Cơ Bản", heading_style))
    story.append(Paragraph(
        "Học sinh lớp 1 làm quen với các hình học đơn giản:",
        styles['BodyText']
    ))
    story.append(Paragraph("• <b>Hình tròn:</b> Không có góc, tròn đều", styles['BodyText']))
    story.append(Paragraph("• <b>Hình vuông:</b> 4 cạnh bằng nhau, 4 góc vuông", styles['BodyText']))
    story.append(Paragraph("• <b>Hình chữ nhật:</b> 4 góc vuông, các cạnh đối bằng nhau", styles['BodyText']))
    story.append(Paragraph("• <b>Hình tam giác:</b> 3 cạnh, 3 góc", styles['BodyText']))
    story.append(Spacer(1, 0.2*inch))
    
    # Word Problems
    story.append(Paragraph("6. Bài Toán Có Lời Văn", heading_style))
    story.append(Paragraph(
        "Bài toán có lời văn giúp học sinh áp dụng toán học vào cuộc sống thực tế.",
        styles['BodyText']
    ))
    story.append(Paragraph(
        "<b>Ví dụ 1:</b> Bạn An có 3 quả táo. Mẹ cho thêm 2 quả nữa. Hỏi bạn An có tất cả "
        "bao nhiêu quả táo?",
        styles['BodyText']
    ))
    story.append(Paragraph(
        "<i>Đáp án: 3 + 2 = 5 quả táo</i>",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(
        "<b>Ví dụ 2:</b> Có 8 con chim đang đậu trên cây. Có 3 con bay đi. Hỏi còn lại "
        "bao nhiêu con chim?",
        styles['BodyText']
    ))
    story.append(Paragraph(
        "<i>Đáp án: 8 - 3 = 5 con chim</i>",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Practice Exercises
    story.append(Paragraph("7. Bài Tập Thực Hành", heading_style))
    story.append(Paragraph(
        "Để giỏi toán, các em cần luyện tập thường xuyên:",
        styles['BodyText']
    ))
    story.append(Paragraph("• Đếm các đồ vật xung quanh: búp bê, xe ô tô, sách vở", styles['BodyText']))
    story.append(Paragraph("• Luyện tập phép cộng và trừ trong phạm vi 20", styles['BodyText']))
    story.append(Paragraph("• Nhận biết và vẽ các hình học cơ bản", styles['BodyText']))
    story.append(Paragraph("• Giải bài toán có lời văn đơn giản", styles['BodyText']))
    story.append(Spacer(1, 0.2*inch))
    
    # Tips for Parents
    story.append(Paragraph("8. Lời Khuyên Cho Phụ Huynh", heading_style))
    story.append(Paragraph(
        "Phụ huynh có thể giúp con học toán hiệu quả hơn bằng cách:",
        styles['BodyText']
    ))
    story.append(Paragraph("• Khuyến khích con đếm đồ vật hàng ngày", styles['BodyText']))
    story.append(Paragraph("• Chơi trò chơi toán học vui nhộn", styles['BodyText']))
    story.append(Paragraph("• Khen ngợi và động viên con khi làm đúng", styles['BodyText']))
    story.append(Paragraph("• Kiên nhẫn và tạo môi trường học tập thoải mái", styles['BodyText']))
    story.append(Paragraph("• Liên hệ toán học với cuộc sống hàng ngày", styles['BodyText']))
    story.append(Spacer(1, 0.2*inch))
    
    # Conclusion
    story.append(Paragraph("Kết Luận", heading_style))
    story.append(Paragraph(
        "Toán học lớp 1 là bước đầu tiên quan trọng trong hành trình học toán của các em. "
        "Với sự hướng dẫn của giáo viên và sự hỗ trợ của gia đình, các em sẽ xây dựng được "
        "nền tảng vững chắc để tiếp tục học tốt ở các lớp cao hơn. Hãy học tập vui vẻ và "
        "không ngừng rèn luyện!",
        styles['BodyText']
    ))
    
    doc.build(story)
    print("✅ Created: grade1_math.pdf")

if __name__ == "__main__":
    print("\n📐 Creating Grade 1 Math PDF...\n")
    create_grade1_math_pdf()
    print("\n✨ Document created successfully in data/files/\n")
