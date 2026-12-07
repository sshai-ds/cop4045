"""A small Flask app for posting and searching comments."""

import csv
import os
import re
from datetime import datetime

from flask import Flask, redirect, render_template, request, session, url_for


APP_DIR = os.path.dirname(os.path.abspath(__file__))
COMMENTS_FILE = os.path.join(APP_DIR, "comments.csv")
FIELDNAMES = ["author", "date_time", "hashtags", "text"]

app = Flask(
    __name__,
    template_folder=os.path.join(APP_DIR, "p5", "templates"),
    static_folder=os.path.join(APP_DIR, "p5", "static"),
)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "local-development-key")


def load_comments():
    """Load comments from the CSV file, creating it with headers if needed.

    Returns:
        list[dict[str, str]]: All saved comments.
    """
    if not os.path.exists(COMMENTS_FILE):
        with open(COMMENTS_FILE, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
            writer.writeheader()
        return []

    with open(COMMENTS_FILE, "r", newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


def save_comment(comment):
    """Append one comment to the CSV file.

    Args:
        comment (dict[str, str]): Comment fields matching FIELDNAMES.
    """
    file_exists = os.path.exists(COMMENTS_FILE)
    with open(COMMENTS_FILE, "a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        if not file_exists or os.path.getsize(COMMENTS_FILE) == 0:
            writer.writeheader()
        writer.writerow(comment)


def newest_first(comments):
    """Sort comments by their saved date and time, newest first.

    Args:
        comments (list[dict[str, str]]): Comments to sort.

    Returns:
        list[dict[str, str]]: Sorted comments.
    """
    return sorted(comments, key=lambda comment: comment.get("date_time", ""), reverse=True)


def search_matches(comments, search_text, author):
    """Return comments matching all search terms and an optional author.

    Args:
        comments (list[dict[str, str]]): Comments to search.
        search_text (str): Words or hashtags that must all match.
        author (str): Optional author name filter.

    Returns:
        list[dict[str, str]]: Matching comments.
    """
    terms = [term.lstrip("#").casefold() for term in re.findall(r"#?[\w]+", search_text)]
    author_filter = author.strip().casefold()
    matches = []
    for comment in comments:
        if author_filter and author_filter not in comment.get("author", "").casefold():
            continue
        searchable_text = (
            comment.get("text", "") + " " + comment.get("hashtags", "")
        ).casefold()
        if all(term in searchable_text for term in terms):
            matches.append(comment)
    return newest_first(matches)


@app.route("/", methods=["GET", "POST"])
def index():
    """Display the comment form and all comments."""
    if request.method == "POST":
        author = request.form.get("user_name", "").strip()
        text = request.form.get("comment", "").strip()
        hashtags = request.form.get("hashtags", "").strip()
        if author:
            session["user_name"] = author
        if author and text:
            save_comment(
                {
                    "author": author,
                    "date_time": datetime.now().astimezone().isoformat(
                        sep=" ", timespec="seconds"
                    ),
                    "hashtags": hashtags,
                    "text": text,
                }
            )
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        user_name=session.get("user_name", ""),
        comments=newest_first(load_comments()),
    )


@app.route("/search", methods=["GET"])
def search():
    """Display comments matching the submitted search filters."""
    search_text = request.args.get("search_text", "").strip()
    author = request.args.get("author", "").strip()
    comments = search_matches(load_comments(), search_text, author)
    return render_template(
        "search.html",
        search_text=search_text,
        author=author,
        comments=comments,
    )


if __name__ == "__main__":
    app.run(debug=True)
