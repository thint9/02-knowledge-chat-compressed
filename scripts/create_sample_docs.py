"""Script to create sample educational documents in DOCX and PDF formats."""

from docx import Document
from docx.shared import Inches, Pt
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
import os

# Create data/files directory if it doesn't exist
os.makedirs("data/files", exist_ok=True)

# ============================================================================
# Document 1: Modern Teaching Methods (DOCX)
# ============================================================================
def create_teaching_methods_docx():
    doc = Document()
    
    # Title
    title = doc.add_heading('Modern Teaching Methods in Education', 0)
    title.alignment = 1  # Center alignment
    
    # Introduction
    doc.add_heading('Introduction', level=1)
    doc.add_paragraph(
        'Education has evolved significantly over the past decades, with new teaching methods '
        'emerging to enhance student engagement and learning outcomes. This document explores '
        'various modern teaching approaches that have proven effective in contemporary classrooms.'
    )
    
    # Active Learning
    doc.add_heading('1. Active Learning', level=1)
    doc.add_paragraph(
        'Active learning involves students in the learning process through activities and discussion. '
        'Rather than passively listening to lectures, students engage with the material through:'
    )
    doc.add_paragraph('• Problem-solving exercises', style='List Bullet')
    doc.add_paragraph('• Group discussions and debates', style='List Bullet')
    doc.add_paragraph('• Hands-on experiments', style='List Bullet')
    doc.add_paragraph('• Peer teaching activities', style='List Bullet')
    
    # Flipped Classroom
    doc.add_heading('2. Flipped Classroom', level=1)
    doc.add_paragraph(
        'The flipped classroom model reverses traditional teaching methods. Students learn new content '
        'at home through videos or readings, and class time is dedicated to exercises, projects, and discussions. '
        'This approach allows for more personalized instruction and deeper understanding of complex topics.'
    )
    
    # Technology Integration
    doc.add_heading('3. Technology-Enhanced Learning', level=1)
    doc.add_paragraph(
        'Technology has become an integral part of modern education. Digital tools and platforms enable:'
    )
    doc.add_paragraph('• Interactive multimedia presentations', style='List Bullet')
    doc.add_paragraph('• Online collaboration and communication', style='List Bullet')
    doc.add_paragraph('• Personalized learning paths with adaptive software', style='List Bullet')
    doc.add_paragraph('• Virtual and augmented reality experiences', style='List Bullet')
    
    # Conclusion
    doc.add_heading('Conclusion', level=1)
    doc.add_paragraph(
        'Modern teaching methods prioritize student engagement, critical thinking, and practical application '
        'of knowledge. By incorporating these approaches, educators can create more dynamic and effective '
        'learning environments that prepare students for the challenges of the 21st century.'
    )
    
    doc.save('data/files/modern_teaching_methods.docx')
    print("✅ Created: modern_teaching_methods.docx")

# ============================================================================
# Document 2: Assessment Strategies (DOCX)
# ============================================================================
def create_assessment_strategies_docx():
    doc = Document()
    
    # Title
    title = doc.add_heading('Effective Assessment Strategies in Education', 0)
    title.alignment = 1
    
    # Introduction
    doc.add_heading('Overview', level=1)
    doc.add_paragraph(
        'Assessment is a critical component of the educational process, providing valuable insights into '
        'student learning and informing instructional decisions. This document outlines various assessment '
        'strategies that support student growth and achievement.'
    )
    
    # Formative Assessment
    doc.add_heading('Formative Assessment', level=1)
    doc.add_paragraph(
        'Formative assessments are ongoing checks for understanding conducted during the learning process. '
        'These assessments help teachers identify gaps in knowledge and adjust instruction accordingly.'
    )
    doc.add_paragraph(
        'Common formative assessment techniques include:'
    )
    doc.add_paragraph('• Exit tickets and quick quizzes', style='List Bullet')
    doc.add_paragraph('• Think-pair-share activities', style='List Bullet')
    doc.add_paragraph('• Observation and questioning', style='List Bullet')
    doc.add_paragraph('• Student self-assessment', style='List Bullet')
    
    # Summative Assessment
    doc.add_heading('Summative Assessment', level=1)
    doc.add_paragraph(
        'Summative assessments evaluate student learning at the end of an instructional unit. '
        'These assessments measure the extent to which students have achieved learning objectives.'
    )
    doc.add_paragraph('Examples include:')
    doc.add_paragraph('• Final exams and unit tests', style='List Bullet')
    doc.add_paragraph('• Research projects and papers', style='List Bullet')
    doc.add_paragraph('• Portfolios showcasing student work', style='List Bullet')
    doc.add_paragraph('• Presentations and demonstrations', style='List Bullet')
    
    # Performance-Based Assessment
    doc.add_heading('Performance-Based Assessment', level=1)
    doc.add_paragraph(
        'Performance-based assessments require students to demonstrate their knowledge and skills '
        'through real-world tasks. This approach evaluates not just what students know, but what '
        'they can do with their knowledge.'
    )
    
    # Authentic Assessment
    doc.add_heading('Authentic Assessment', level=1)
    doc.add_paragraph(
        'Authentic assessments mirror real-world challenges and contexts. Students apply their learning '
        'to practical situations, developing problem-solving skills and critical thinking abilities.'
    )
    
    # Best Practices
    doc.add_heading('Best Practices', level=1)
    doc.add_paragraph(
        'Effective assessment requires clear learning objectives, multiple measures of understanding, '
        'timely feedback, and opportunities for student reflection. Teachers should use a variety of '
        'assessment methods to gain a comprehensive picture of student learning.'
    )
    
    doc.save('data/files/assessment_strategies.docx')
    print("✅ Created: assessment_strategies.docx")

# ============================================================================
# Document 3: Student Engagement Techniques (PDF)
# ============================================================================
def create_engagement_pdf():
    doc = SimpleDocTemplate(
        "data/files/student_engagement.pdf",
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
        textColor='darkblue',
        spaceAfter=30,
        alignment=1  # Center
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor='darkblue',
        spaceAfter=12,
        spaceBefore=12
    )
    
    story = []
    
    # Title
    story.append(Paragraph("Student Engagement Techniques", title_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Introduction
    story.append(Paragraph("Introduction", heading_style))
    story.append(Paragraph(
        "Student engagement is essential for effective learning. Engaged students are more likely to "
        "retain information, develop critical thinking skills, and achieve academic success. This document "
        "explores various techniques to increase student engagement in the classroom.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Interactive Activities
    story.append(Paragraph("1. Interactive Activities", heading_style))
    story.append(Paragraph(
        "Interactive activities transform passive learners into active participants. These activities "
        "include games, simulations, role-playing, and collaborative projects. By making learning fun "
        "and interactive, teachers can capture student interest and maintain their attention throughout "
        "the lesson.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Questioning Strategies
    story.append(Paragraph("2. Effective Questioning Strategies", heading_style))
    story.append(Paragraph(
        "Strategic questioning encourages students to think deeply about the material. Open-ended questions "
        "promote critical thinking, while wait time after questions allows students to formulate thoughtful "
        "responses. Teachers should ask questions that challenge students to analyze, evaluate, and create, "
        "moving beyond simple recall.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Real-World Connections
    story.append(Paragraph("3. Making Real-World Connections", heading_style))
    story.append(Paragraph(
        "Students engage more readily when they understand how their learning applies to real life. "
        "Teachers can increase relevance by connecting lessons to current events, career applications, "
        "and students' personal experiences. Case studies, guest speakers, and field trips help bridge "
        "the gap between classroom learning and the real world.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Choice and Autonomy
    story.append(Paragraph("4. Providing Choice and Autonomy", heading_style))
    story.append(Paragraph(
        "Giving students choices in their learning increases motivation and engagement. Options might "
        "include choosing research topics, selecting from different assignment formats, or deciding how "
        "to demonstrate their understanding. This autonomy helps students develop ownership of their learning.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Collaborative Learning
    story.append(Paragraph("5. Collaborative Learning", heading_style))
    story.append(Paragraph(
        "Collaborative learning activities promote engagement through social interaction. Group work, "
        "peer review, and cooperative projects allow students to learn from each other while developing "
        "communication and teamwork skills. Structured collaboration ensures all students participate "
        "and contribute to the group's success.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Feedback and Recognition
    story.append(Paragraph("6. Timely Feedback and Recognition", heading_style))
    story.append(Paragraph(
        "Regular, specific feedback helps students understand their progress and areas for improvement. "
        "Recognizing student effort and achievement, both publicly and privately, boosts confidence and "
        "motivation. Feedback should be constructive, focusing on growth and next steps rather than just "
        "pointing out mistakes.",
        styles['BodyText']
    ))
    story.append(Spacer(1, 0.2*inch))
    
    # Conclusion
    story.append(Paragraph("Conclusion", heading_style))
    story.append(Paragraph(
        "Student engagement requires intentional planning and varied instructional strategies. By incorporating "
        "interactive activities, meaningful questions, real-world connections, student choice, collaboration, "
        "and timely feedback, teachers can create engaging learning environments where all students thrive. "
        "The key is to know your students, remain flexible, and continuously reflect on what works best.",
        styles['BodyText']
    ))
    
    doc.build(story)
    print("✅ Created: student_engagement.pdf")

# ============================================================================
# Main execution
# ============================================================================
if __name__ == "__main__":
    print("\n📚 Creating sample educational documents...\n")
    create_teaching_methods_docx()
    create_assessment_strategies_docx()
    create_engagement_pdf()
    print("\n✨ All documents created successfully in data/files/\n")
