"""Case studies cleared for the portfolio review."""

PROJECTS = [
    {
        "id": 1,
        "slug": "aurora",
        "title": "Aurora",
        "label": "Engineering portfolio",
        "desc": "A Flask portfolio with project case studies, a downloadable CV and accessible navigation.",
        "tech": ["Python", "Flask", "Jinja", "SQLite", "JavaScript"],
        "source": "https://github.com/achimugud1-bit/Aurora",
        "demo": "https://aurora-delta-two.vercel.app/",
        "demo_label": "Open the currently published version",
        "image": "",
        "implementation": "Flask renders the pages and serves project metadata and the CV. A separate case-study template keeps portfolio content apart from routing. The local contact form stores messages in SQLite.",
        "decision": "Use a single-column work list and plain navigation. Make background motion optional. Keep contact on the hosted version through email because its local filesystem cannot provide durable storage.",
        "evidence": "Local smoke tests cover routes, navigation links, the CV download, and the local contact form and portfolio guide.",
        "limits": "The published site is the earlier version. This version is awaiting review.",
    },
]
