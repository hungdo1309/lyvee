"""Generate LyVee store legal/support Word docs in LyveeInvest style."""

from __future__ import annotations

import os
from docx import Document
from docx.shared import Pt, Inches

OUT_DIRS = [
    r"C:\Users\hungd\Downloads",
    r"C:\Users\hungd\Projects\lyvee\docs\word",
]


def set_run_font(run, size=11, bold=None):
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold


def add_marked_runs(paragraph, text, size=11):
    remaining = text
    while True:
        start = remaining.find("**")
        if start < 0:
            if remaining:
                run = paragraph.add_run(remaining)
                set_run_font(run, size=size)
            break
        if start > 0:
            run = paragraph.add_run(remaining[:start])
            set_run_font(run, size=size)
        remaining = remaining[start + 2 :]
        end = remaining.find("**")
        if end < 0:
            run = paragraph.add_run("**" + remaining)
            set_run_font(run, size=size)
            break
        run = paragraph.add_run(remaining[:end])
        set_run_font(run, size=size, bold=True)
        remaining = remaining[end + 2 :]


def add_title(doc, text):
    p = doc.add_paragraph(style="Title")
    run = p.add_run(text)
    set_run_font(run, size=26, bold=True)


def add_normal(doc, text):
    p = doc.add_paragraph(style="Normal")
    add_marked_runs(p, text)


def add_h1(doc, text):
    p = doc.add_heading(text, level=1)
    for run in p.runs:
        set_run_font(run, size=16, bold=True)


def add_h2(doc, text):
    p = doc.add_heading(text, level=2)
    for run in p.runs:
        set_run_font(run, size=13, bold=True)


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    add_marked_runs(p, text)


def blank(doc):
    doc.add_paragraph()


def new_doc():
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)
    return doc


def save_all(doc, filename):
    for d in OUT_DIRS:
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, filename)
        doc.save(path)
        print("wrote", path)


def build_privacy():
    doc = new_doc()
    add_title(doc, "Privacy Policy — LyVee")
    blank(doc)
    add_normal(doc, "Effective date: December 3, 2026")
    blank(doc)
    add_normal(
        doc,
        "LyVee (“the App”) is provided by Hung Do, operating as LyVee Labs (“we,” “us”).",
    )
    blank(doc)
    add_normal(
        doc,
        "This Privacy Policy explains what information is involved when you use the App. By using the App, you agree to this policy.",
    )
    blank(doc)

    add_h1(doc, "Summary")
    blank(doc)
    for item in [
        "The App **does** require an account (email, Sign in with Apple, or Google Sign-In).",
        "Household content you create is stored in **our cloud** (Firebase) so members of your groups can stay in sync.",
        "We use that data to run shared tasks, calendar, trips, documents, expenses, comments, and reminders.",
        "We do **not** sell your personal information.",
        "We do **not** use the App for third-party advertising or tracking for ads.",
    ]:
        add_bullet(doc, item)
    blank(doc)

    add_h1(doc, "Information we process")
    blank(doc)
    add_h2(doc, "Account and profile")
    blank(doc)
    add_normal(doc, "When you create or sign in to an account, we process:")
    blank(doc)
    for item in [
        "Name and email address",
        "Authentication identifiers from email sign-in, Sign in with Apple, or Google Sign-In",
        "Password credentials for email sign-in (handled by our authentication provider; we do not store passwords as plain text)",
    ]:
        add_bullet(doc, item)
    blank(doc)

    add_h2(doc, "Group and household content")
    blank(doc)
    add_normal(
        doc,
        "To provide shared household features, we store content you and other members create in groups, such as:",
    )
    blank(doc)
    for item in [
        "Groups you belong to, roles (for example owner or member), and invite-related information",
        "Tasks, calendar items, documents metadata, trip plans, expenses and settlements, comments, and feedback you submit",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(
        doc,
        "Content you add to a group may be visible to other members of that group based on the App’s visibility and permission settings. Do not put information in a shared group that you are not comfortable sharing with those members.",
    )
    blank(doc)

    add_h2(doc, "Device and technical data")
    blank(doc)
    add_normal(doc, "We may process:")
    blank(doc)
    for item in [
        "Push notification tokens and related device identifiers used to deliver reminders",
        "App version and basic diagnostic information needed to operate the service",
        "Usage signals inherent to cloud sync (for example create/update timestamps)",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(
        doc,
        "Location is used only when you search for places while planning trips, and only if you grant permission. We do not require access to your contacts or photos unless a future feature asks and you grant it.",
    )
    blank(doc)

    add_h2(doc, "Sign-in providers")
    blank(doc)
    add_normal(
        doc,
        "If you choose Sign in with Apple or Google Sign-In, Apple or Google also process information under their own policies. This Privacy Policy does not control those third-party services.",
    )
    blank(doc)

    add_h1(doc, "How we use information")
    blank(doc)
    add_normal(doc, "We use the information above to:")
    blank(doc)
    for item in [
        "Create and manage accounts",
        "Provide group sharing and real-time sync",
        "Send reminders and activity notifications you enable",
        "Operate expense, trip, document, and collaboration features",
        "Respond to feedback and support requests",
        "Maintain security, prevent abuse, and improve reliability",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(
        doc,
        "We do **not** use this information to build advertising profiles or to track you across other companies’ apps and websites for ads.",
    )
    blank(doc)

    add_h1(doc, "Sharing")
    blank(doc)
    add_normal(doc, "We do not sell personal information.")
    blank(doc)
    add_normal(doc, "We may share limited data with:")
    blank(doc)
    for item in [
        "Infrastructure providers that host the App backend (currently Google Firebase and related services), processing on our behalf",
        "Expo / Apple / Google systems involved in app distribution and push delivery where applicable",
        "Other members of groups you join, for content shared inside those groups",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(
        doc,
        "We may disclose information if required by law or to protect rights, safety, or the integrity of the service. We may also transfer information in connection with a merger, acquisition, or asset transfer, subject to appropriate safeguards.",
    )
    blank(doc)

    add_h1(doc, "Data retention")
    blank(doc)
    for item in [
        "**While your account is active:** we retain account and content data as needed to provide the App.",
        "**After deletion:** we delete account-linked data as described in our Account Deletion page. We may retain limited records for security, disputes, legal compliance, or backups for a period consistent with those purposes.",
    ]:
        add_bullet(doc, item)
    blank(doc)

    add_h1(doc, "Security")
    blank(doc)
    add_normal(
        doc,
        "We take reasonable measures to protect the App and backend, including encrypted transport and provider-managed authentication. No method of transmission or storage is 100% secure. You can help by using a strong password (for email sign-in) and protecting your devices.",
    )
    blank(doc)

    add_h1(doc, "Children’s privacy")
    blank(doc)
    add_normal(
        doc,
        "The App is not directed to children under 13. We do not knowingly collect personal information from children under 13. If you believe a child has provided personal information to us through the App, contact us and we will take appropriate steps.",
    )
    blank(doc)

    add_h1(doc, "Your choices")
    blank(doc)
    for item in [
        "Update some account details in Settings",
        "Leave groups and manage notification permissions on your device",
        "Request account or data assistance by email or in-app feedback",
        "Request account deletion (see the LyVee Account Deletion page linked from the store listing)",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(
        doc,
        "Depending on where you live, you may have rights to access, correct, delete, or obtain information about certain personal data, or to appeal a denial where local law provides that right. Email us at the address below to make a request. We will respond as required by applicable law.",
    )
    blank(doc)

    add_h1(doc, "International processing")
    blank(doc)
    add_normal(
        doc,
        "We may process information in the United States and other countries where our service providers operate. If you use the App from another country, your information may be transferred to and processed in locations that may have different data-protection rules than your own.",
    )
    blank(doc)

    add_h1(doc, "Changes")
    blank(doc)
    add_normal(
        doc,
        "We may update this Privacy Policy from time to time. The effective date at the top will change when we do. Continued use of the App after an update means you accept the revised policy, except where law requires a different form of consent.",
    )
    blank(doc)

    add_h1(doc, "Contact")
    blank(doc)
    add_normal(doc, "Email: **lyveelabs@gmail.com**")
    blank(doc)
    add_normal(doc, "Subject ideas: “LyVee privacy” or “LyVee data request”")
    save_all(doc, "LyVee Privacy Policy.docx")


def build_support():
    doc = new_doc()
    add_title(doc, "LyVee Support")
    blank(doc)
    add_normal(doc, "Thanks for using **LyVee**.")
    blank(doc)

    add_h1(doc, "Contact")
    blank(doc)
    add_normal(doc, "Email: **lyveelabs@gmail.com**")
    blank(doc)
    add_normal(doc, "Please include:")
    blank(doc)
    for item in [
        "Device model and iOS / Android version",
        "What you were doing (sign-in, groups, tasks, trips, expenses, etc.)",
        "Screenshots if useful",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(doc, "We usually reply within a few business days.")
    blank(doc)

    add_h1(doc, "Common questions")
    blank(doc)

    add_h2(doc, "Do I need an account?")
    blank(doc)
    add_normal(
        doc,
        "Yes. Sign in with email, Sign in with Apple, or Google Sign-In to use LyVee.",
    )
    blank(doc)

    add_h2(doc, "How do groups work?")
    blank(doc)
    add_normal(
        doc,
        "Create a household/group or join with an invite code. Shared tasks, calendar items, trips, documents, and expenses live in that group so everyone stays in sync.",
    )
    blank(doc)

    add_h2(doc, "Where is my data stored?")
    blank(doc)
    add_normal(
        doc,
        "In our cloud backend (Firebase) so members of your groups can see shared content in real time. See the LyVee Privacy Policy for details.",
    )
    blank(doc)

    add_h2(doc, "How do I delete my account?")
    blank(doc)
    add_normal(
        doc,
        "Email **lyveelabs@gmail.com** with subject “LyVee account deletion request” and the email on your account. You can also use **Settings → Request account deletion** (or Send feedback) in the app. Full details are on the LyVee Account Deletion page linked from the store listing.",
    )
    blank(doc)

    add_h2(doc, "Notifications and location")
    blank(doc)
    add_normal(
        doc,
        "Push reminders are optional and controlled by your device settings. Location is only used for place search when planning trips, and only if you allow it.",
    )
    blank(doc)

    add_h2(doc, "Something’s broken")
    blank(doc)
    add_normal(
        doc,
        "Email **lyveelabs@gmail.com** with the details above. Include your account email if the issue is about sign-in, groups, or missing data.",
    )
    blank(doc)

    add_h1(doc, "Privacy")
    blank(doc)
    add_normal(
        doc,
        "See the LyVee Privacy Policy linked from the App Store / Google Play listing.",
    )
    save_all(doc, "LyVee Support.docx")


def build_deletion():
    doc = new_doc()
    add_title(doc, "LyVee — Account & data deletion")
    blank(doc)
    add_normal(doc, "Effective date: December 3, 2026")
    blank(doc)
    add_normal(
        doc,
        "Use this page to request deletion of your LyVee account and associated data. You do **not** need the app installed to submit a request.",
    )
    blank(doc)

    add_h1(doc, "How to request deletion")
    blank(doc)
    add_normal(doc, "Email **lyveelabs@gmail.com** with:")
    blank(doc)
    for item in [
        "**Subject:** LyVee account deletion request",
        "The **email address** on your LyVee account",
        "Optional: your display name",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(
        doc,
        "You can also send the same request from the LyVee app: **Settings → Request account deletion** (or **Send feedback**), or by emailing from the address linked to your account.",
    )
    blank(doc)

    add_h1(doc, "What we delete")
    blank(doc)
    add_normal(
        doc,
        "After we verify the request, we delete account and associated app data, including for example:",
    )
    blank(doc)
    for item in [
        "Your user profile (name, email, auth account)",
        "Group memberships tied to your account",
        "Items, comments, and other content you created (where it is safe to remove without breaking other members’ shared data)",
        "Expense participation and related records tied to your account where applicable",
        "Push notification tokens and device identifiers stored for your account",
        "Feedback you submitted under that account",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(
        doc,
        "Shared household content created by **other** members of a group is not deleted solely because you leave; group owners may still have their own data.",
    )
    blank(doc)

    add_h1(doc, "What we may retain")
    blank(doc)
    add_normal(doc, "We may retain limited information when required for:")
    blank(doc)
    for item in [
        "Security, fraud prevention, or abuse investigation",
        "Legal, tax, or regulatory obligations",
        "Resolving disputes",
        "Backup systems for a limited period before permanent purge",
    ]:
        add_bullet(doc, item)
    blank(doc)
    add_normal(doc, "Any retained data is kept only as long as needed for those purposes.")
    blank(doc)

    add_h1(doc, "Timing")
    blank(doc)
    add_normal(
        doc,
        "We aim to complete verified deletion requests within **30 days**. You will receive a confirmation email when the request is received and when deletion is complete (or if we need more information to verify ownership of the account).",
    )
    blank(doc)

    add_h1(doc, "Warning")
    blank(doc)
    add_normal(
        doc,
        "Account deletion is **permanent**. You will lose access to LyVee groups and content associated with your account. This cannot be undone.",
    )
    blank(doc)

    add_h1(doc, "Contact")
    blank(doc)
    add_normal(doc, "Questions about deletion: **lyveelabs@gmail.com**")
    blank(doc)
    add_normal(doc, "LyVee is provided by Hung Do, operating as LyVee Labs.")
    save_all(doc, "LyVee Account Deletion.docx")


if __name__ == "__main__":
    build_privacy()
    build_support()
    build_deletion()
    print("done")
