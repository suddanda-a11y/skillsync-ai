
import os

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_career_report(results, output_path):

    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    document = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#243B64"),
        fontSize=22,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "ReportHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#243B64"),
        spaceBefore=14,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    # Title
    story.append(
        Paragraph("SkillSync AI", title_style)
    )

    story.append(
        Paragraph(
            "Career Intelligence and Resume Analysis Report",
            normal_style
        )
    )

    story.append(Spacer(1, 18))

    # Career information
    story.append(
        Paragraph("Career Profile", heading_style)
    )

    profile_data = [
        ["Target Role", str(results.get("target_role", "Not specified"))],
        ["Experience Level", str(results.get("experience_level", "Not specified"))],
        ["TF-IDF Match Score", f'{results.get("tfidf_score", 0)}%'],
        [
            "Semantic Similarity",
            (
                f'{results["semantic_score"]}%'
                if results.get("semantic_score") is not None
                else "Unavailable"
            )
        ]
    ]

    profile_table = Table(
        profile_data,
        colWidths=[160, 300]
    )

    profile_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E8EEF7")),
            ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#243B64")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ])
    )

    story.append(profile_table)

    # Skill analysis
    gap = results.get("skill_gap_results", {})

    story.append(
        Paragraph("Skill Gap Analysis", heading_style)
    )

    story.append(
        Paragraph(
            f'Total Required Skills: {gap.get("total_skills", 0)}',
            normal_style
        )
    )

    story.append(
        Paragraph(
            f'Matched Skills: {gap.get("matched_count", 0)}',
            normal_style
        )
    )

    story.append(
        Paragraph(
            f'Missing Skills: {gap.get("missing_count", 0)}',
            normal_style
        )
    )

    story.append(
        Paragraph(
            f'Skill Coverage: {gap.get("coverage_percentage", 0)}%',
            normal_style
        )
    )

    story.append(Spacer(1, 8))

    # Matched skills
    story.append(
        Paragraph("Matched Skills", heading_style)
    )

    matched = gap.get("matched_skills", [])

    story.append(
        Paragraph(
            ", ".join(matched) if matched else "No matched skills found.",
            normal_style
        )
    )

    # Missing skills
    story.append(
        Paragraph("Missing Skills", heading_style)
    )

    missing = gap.get("missing_skills", [])

    story.append(
        Paragraph(
            ", ".join(missing) if missing else "No missing skills found.",
            normal_style
        )
    )

    # Priority analysis
    story.append(
        Paragraph("Skill Priority Analysis", heading_style)
    )

    priority_data = [
        ["Skill", "Priority", "Reason"]
    ]

    for item in results.get("priority_results", []):

        priority_data.append([
            item.get("skill", ""),
            item.get("priority", ""),
            Paragraph(
                str(item.get("reason", "")),
                normal_style
            )
        ])

    if len(priority_data) > 1:

        priority_table = Table(
            priority_data,
            colWidths=[110, 75, 275],
            repeatRows=1
        )

        priority_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B64")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 7),
                ("VALIGN", (0, 0), (-1, -1), "TOP")
            ])
        )

        story.append(priority_table)

    else:

        story.append(
            Paragraph("No missing skills identified.", normal_style)
        )

    # Learning roadmap
    story.append(
        Paragraph("Personalized Learning Roadmap", heading_style)
    )

    roadmap_data = [
        ["Week", "Skill", "Learning Task", "Hours"]
    ]

    for item in results.get("roadmap", []):

        roadmap_data.append([
            str(item.get("week", "")),
            str(item.get("skill", "")),
            Paragraph(
                str(item.get("task", "")),
                normal_style
            ),
            str(item.get("estimated_hours", ""))
        ])

    if len(roadmap_data) > 1:

        roadmap_table = Table(
            roadmap_data,
            colWidths=[40, 90, 255, 55],
            repeatRows=1
        )

        roadmap_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B64")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 7),
                ("VALIGN", (0, 0), (-1, -1), "TOP")
            ])
        )

        story.append(roadmap_table)

    else:

        story.append(
            Paragraph("No learning roadmap required.", normal_style)
        )

    # Resume improvement checklist
    story.append(
        Paragraph("Resume Improvement Suggestions", heading_style)
    )

    for suggestion in results.get("improvement_checklist", []):

        story.append(
            Paragraph(
                f"• {suggestion}",
                normal_style
            )
        )

        story.append(Spacer(1, 5))

    # Footer note
    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Generated by SkillSync AI. Match scores indicate text similarity "
            "and are not hiring probabilities. Review all recommendations "
            "and ensure your resume statements are accurate.",
            styles["Italic"]
        )
    )

    document.build(story)

    return output_path
