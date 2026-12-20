import zipfile
import json
import re
import shutil
from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "transcript_sources"
ZIP_FILE = SOURCE / "project northwind chat history.zip"
OUTPUT = BASE / "Northwind_Transcript_Package"
TRANSCRIPTS = OUTPUT / "transcripts"

if OUTPUT.exists():
    shutil.rmtree(OUTPUT)

TRANSCRIPTS.mkdir(parents=True)

def extract_text(content):
    if isinstance(content, str):
        return content

    if isinstance(content, dict):
        parts = content.get("parts", [])
        if isinstance(parts, list):
            result = []
            for part in parts:
                if isinstance(part, str):
                    result.append(part)
                else:
                    result.append(
                        "[Attachment / multimodal reference: "
                        + json.dumps(part, ensure_ascii=False)
                        + "]"
                    )
            return "\n".join(result)

        return "[Non-text content: " + json.dumps(
            content, ensure_ascii=False
        ) + "]"

    if isinstance(content, list):
        return "\n".join(
            str(x) if isinstance(x, str)
            else "[Attachment: " + json.dumps(x, ensure_ascii=False) + "]"
            for x in content
        )

    return str(content)


def get_messages(conversation):
    mapping = conversation.get("mapping", {})
    messages = []

    for node in mapping.values():
        message = node.get("message") if isinstance(node, dict) else None

        if not isinstance(message, dict):
            continue

        author = message.get("author", {})
        role = author.get("role", "unknown")
        content = extract_text(message.get("content", {}))
        timestamp = message.get("create_time") or 0
        recipient = message.get("recipient", "")

        messages.append((timestamp, role, recipient, content))

    messages.sort(key=lambda item: item[0])
    return messages


with zipfile.ZipFile(ZIP_FILE, "r") as archive:
    conversations = []

    for filename in (
        "conversations-000.json",
        "conversations-001.json"
    ):
        data = json.loads(archive.read(filename).decode("utf-8"))
        if isinstance(data, list):
            conversations.extend(data)

    selected = []

    for conversation in conversations:
        title = conversation.get("title", "")

        if (
            title == "Assignment Project Review"
            or re.fullmatch(
                r"Assignment Project Review \(\d+\)", title
            )
        ):
            selected.append(conversation)

    def review_number(conversation):
        title = conversation["title"]
        match = re.search(r"\((\d+)\)", title)
        return 0 if match is None else int(match.group(1))

    selected.sort(key=review_number)

    if len(selected) != 37:
        raise ValueError(
            f"Expected 37 conversations, found {len(selected)}"
        )

    for index, conversation in enumerate(selected, start=1):
        title = conversation.get("title", f"Review {index}")

        lines = [
            f"# {title}",
            "",
            "Source: Original ChatGPT conversation export.",
            "Messages are arranged chronologically.",
            "Non-text attachment references are represented as placeholders.",
            ""
        ]

        for timestamp, role, recipient, content in get_messages(conversation):
            heading = role.upper()

            if recipient and recipient != "all":
                heading += f" -> {recipient}"

            if timestamp:
                date = datetime.fromtimestamp(
                    timestamp, timezone.utc
                ).astimezone().isoformat(timespec="seconds")
                heading += f" | {date}"

            lines.extend([
                f"## {heading}",
                "",
                content or "[No text content]",
                ""
            ])

        output_file = TRANSCRIPTS / f"Assignment_Review_{index}.md"
        output_file.write_text(
            "\n".join(lines),
            encoding="utf-8"
        )

# Copy the three original PDFs without changing their contents.
pdf_files = [
    ("assignment 38.pdf", "Assignment_Review_38.pdf"),
    ("assignment 39.pdf", "Assignment_Review_39.pdf"),
    ("Assignment 40.pdf", "Assignment_Review_40.pdf")
]

for source_name, destination_name in pdf_files:
    source = SOURCE / source_name

    if not source.exists():
        raise FileNotFoundError(source)

    shutil.copy2(source, TRANSCRIPTS / destination_name)

# Transcript package README
(TRANSCRIPTS / "README.md").write_text(
    """# Northwind Project Transcripts

This folder contains 37 Markdown conversation transcripts extracted
from the original ChatGPT export, along with the original PDFs for
Assignment Reviews 38, 39 and 40.

Messages are ordered chronologically. Non-text attachments are
represented by references/placeholders where the export does not
contain their underlying binary content.
""",
    encoding="utf-8"
)

print("Transcript extraction completed.")
print("Markdown conversations:", len(selected))
print("Original PDFs copied:", 3)
print("Output folder:", OUTPUT)