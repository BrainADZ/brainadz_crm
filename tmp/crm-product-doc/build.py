from pathlib import Path
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

root = Path.cwd()
out = root / "outputs" / "BrainADZ CRM Product Overview.docx"
doc = Document()
props = doc.core_properties
props.title = "BrainADZ CRM Product Overview"
props.subject = "Client overview of sales, operations and access management"
props.author = "BrainADZ"
props.last_modified_by = "BrainADZ"
props.comments = ""
sec = doc.sections[0]
sec.page_width = Inches(8.27)
sec.page_height = Inches(11.69)
sec.top_margin = Inches(.72)
sec.bottom_margin = Inches(.67)
sec.left_margin = sec.right_margin = Inches(.85)
sec.footer_distance = Inches(.33)

def style(name, size, color, before=0, after=0, bold=False, line=1.19):
    if name not in doc.styles:
        doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    s = doc.styles[name]
    s.font.name = "Calibri"
    s.font.size = Pt(size)
    s.font.bold = bold
    s.font.italic = False
    s.font.color.rgb = RGBColor.from_string(color)
    f = s.paragraph_format
    f.space_before = Pt(before)
    f.space_after = Pt(after)
    f.line_spacing = line
    f.widow_control = True
    for tag in s.element.xpath('./w:pPr/w:pBdr'):
        tag.getparent().remove(tag)
    return s

style("Normal", 11.5, "26364A", 0, 7)
style("Title", 31, "000000", 0, 10, True, 1.06)
style("Heading 1", 25, "000000", 0, 9, True, 1.08)
style("Heading 2", 14, "000000", 13, 4, True, 1.13)
style("CRM Intro", 12.5, "26364A", 0, 10, False, 1.23)
style("List Bullet", 11.5, "26364A", 0, 5, False, 1.18)
style("Footer", 9, "485A71")
style("Brand", 10, "000000", 0, 17, True)
for name in ("Title", "Heading 1", "Heading 2", "Brand"):
    doc.styles[name].paragraph_format.keep_with_next = True

def feature(title, bullets):
    doc.add_heading(title, level=2)
    for label, content in bullets:
        p = doc.add_paragraph(style="List Bullet")
        p.add_run(label + ". ").bold = True
        p.add_run(content)

logo = root / "crm-dashboard" / "public" / "main-logo.png"
p = doc.add_paragraph(style="Brand")
p.add_run().add_picture(str(logo), width=Inches(1.65))
p.runs[0]._element.xpath(".//wp:docPr")[0].set("descr", "BrainADZ logo")
doc.add_paragraph("BrainADZ CRM Product Overview", "Title")
doc.add_paragraph(
    "BrainADZ CRM gives teams one workspace to manage enquiries, assign leads, schedule meetings, "
    "send quotations and track project work. Sales teams can see who owns each lead and what is due next. "
    "Managers can review the pipeline and team workload from their dashboards.",
    "CRM Intro")
feature("Lead Capture and Client Management", [
    ("Bring leads into the CRM", "Add leads manually, import Excel account lists, or receive enquiries from connected Marketing and Live website forms. Search and filter records and export filtered account lists as CSV."),
    ("Assign ownership", "Allocate individual records or batches to salespeople, organize account lists with labels, and review assigned records and their progress."),
    ("Keep a follow-up history", "Record a lead status, add remarks and schedule the next follow-up. Use your work views and in-app reminders to see what is due.")
])
feature("Website Enquiries and Demo Requests", [
    ("Manage inbound enquiries", "Review contact information and requirements from connected website forms, then update statuses and add remarks to keep a record of follow-up."),
    ("Track demo requests", "Authorized Live team users can review product interest, requirements, campaign source and email delivery status, and update follow-up notes.")
])
feature("Dashboards and Sales Reporting", [
    ("Executive dashboard", "Review sales pipeline stages, conversion performance, pending calls, upcoming meetings and sales assignments across the records you can access."),
    ("Sales dashboard", "See your assigned lists, follow-ups, lead status, conversions and upcoming meetings from one view.")
])

p = doc.add_heading("Meetings Quotations and Delivery", level=1)
p.paragraph_format.page_break_before = True
doc.add_paragraph("Keep sales activity and commercial documents organized, then give delivery teams a place to manage the work.", "CRM Intro")
feature("Meeting Scheduling and Reminders", [
    ("Schedule online and in-person meetings", "Add the date, time, participants and agenda. Link the meeting to a client record when relevant and add an online meeting link or a location."),
    ("See what is coming up", "Review today's, upcoming and past meetings. In-app reminders help staff stay on top of their schedule. Email reminders are available when email delivery is configured.")
])
feature("Quotations and Marketing Proposals", [
    ("Prepare client documents", "Use quotation and marketing proposal formats with client details, scope, line items, GST, fixed or percentage discounts, validity dates and payment terms as applicable."),
    ("Share and track outcomes", "Preview and download a PDF or email it from the CRM when email delivery is configured. Track statuses such as Draft, Sent, Accepted, Sale, Rejected and Expired.")
])
feature("Projects and Tasks", [
    ("Organize delivery", "Set up projects, manage project members and assign tasks with priorities, due dates and statuses."),
    ("Review team workload", "Use My Tasks, the task board and Team Workload to see who owns the work and which tasks are open.")
])
feature("Development Daily Reporting", [
    ("Record work and hours", "Development staff can save drafts, submit daily project updates, record hours, add notes and attach supporting screenshots or PDFs."),
    ("Review submissions", "Authorized managers can filter reports by date, employee, project and submission status.")
])

p = doc.add_heading("Business Operations and Access", level=1)
p.paragraph_format.page_break_before = True
doc.add_paragraph("Teams can maintain communication, campaign, finance and document records in the same workspace, with access based on their responsibilities.", "CRM Intro")
feature("Communication and Marketing", [
    ("Communication Hub", "Log client touchpoints across calls, email, WhatsApp, SMS and other channels, with a message or note, status and owner."),
    ("Marketing Hub", "Track campaign owners, channel, spend, impressions, clicks, leads and conversions. Record performance measures such as ROI, cost per lead and click-through rate.")
])
feature("Accounting and Documents", [
    ("Accounting", "Maintain quotation and invoice records with GST, discounts, due dates, amounts paid and outstanding balances."),
    ("Documents", "Maintain a document register with categories, project references, owners, access labels, file links and notes.")
])
feature("Employees and Permissions", [
    ("Manage employee access", "Maintain employee profiles and assign access by business unit, department, team and role."),
    ("Control what each role can see and do", "Configure module permissions and data scope, preview effective access and review permission activity in the audit log.")
])
feature("Integration Availability", [
    ("Website and email", "Website capture requires a connected form. Quotation emails and meeting email reminders require email delivery setup."),
    ("WhatsApp and Exhibits", "The WhatsApp campaign screen is a demo with message previews and simulated delivery. Exhibits website enquiry capture is marked Coming Soon.")
])

f = sec.footer.paragraphs[0]
f.alignment = WD_ALIGN_PARAGRAPH.RIGHT
f.add_run("BrainADZ CRM  /  ")
field = OxmlElement("w:fldSimple")
field.set(qn("w:instr"), "PAGE")
r = OxmlElement("w:r")
t = OxmlElement("w:t")
t.text = "1"
r.append(t)
field.append(r)
f._p.append(field)
doc.save(out)
print(out)

