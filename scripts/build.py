"""Draws every image of the profile README. Standard library only.

    python scripts/build.py          # assets/*.svg
    python scripts/build.py live     # dist/*.svg, from GitHub, Google Play and the App Store
"""
import sys
from pathlib import Path

from arcade import cards, city, hero, missions
from arcade import sprites as s
from arcade.theme import BLUE, GREEN, ORANGE, PURPLE, RED, YELLOW

ROOT = Path(__file__).resolve().parent.parent
USER = "jbeleno"

PROJECTS = {
    "navaja": cards.project(
        "~/mac/navaja", "NAVAJA", s.NOTCH, YELLOW,
        ["Your Mac's notch, made useful:", "music, files, screenshots with", "OCR and an encrypted vault."],
        [("8", "notch tabs"), ("12.8K", "lines of Swift"), ("0", "dependencies")],
        "Swift 6 · SwiftUI · AppKit · CryptoKit", 2.4, delay=5.5),
    "parqueadero": cards.project(
        "~/backend/parqueadero", "PARKING", s.CAR, RED,
        ["Multi-tenant parking platform:", "live spots, plate recognition,", "billing, bookings and reports."],
        [("260", "endpoints"), ("311", "tests"), ("YOLO", "plate OCR")],
        "Java 21 · Spring Boot 4 · PostGIS · STOMP", .5, delay=1),
    "residence": cards.project(
        "~/backend/residence", "RESIDENCE", s.TOWER, BLUE,
        ["SaaS for residential condos:", "billing, visitors, bookings and", "a RAG chatbot over the domain."],
        [("130+", "endpoints"), ("908", "tests"), ("RLS", "per condo")],
        "FastAPI · SQLAlchemy 2 · pgvector · Gemini", 1.8, delay=2),
    "rosaline": cards.project(
        "~/backend/rosaline", "ROSALINE", s.CUPCAKE, PURPLE,
        ["Store built for a bakery: guest", "checkout, delivery slots, daily", "board and audit log."],
        [("330", "API tests"), ("38", "browser flows"), ("JWT", "roles")],
        "FastAPI · Alembic · React 19 · TypeScript", .9, delay=3),
    "commits": cards.project(
        "~/ai/commit-classifier", "COMMIT AI", s.BRANCH, GREEN,
        ["Says what kind of commit it is", "from the message and the diff.", "CLI, Git hook and demo."],
        [("65%", "on unseen repos"), ("94%", "when it writes"), ("236", "tests")],
        "NumPy · Git hooks · Streamlit · Ollama", 1.2, delay=4),
    "lettuce": cards.project(
        "~/ai/lettuce-classifier", "LETTUCE AI", s.LETTUCE, GREEN,
        ["Reads a hydroponic tray pod by", "pod and says which lettuces", "are ready to pick."],
        [("92%", "unseen machines"), ("5", "pod stages"), ("4MB", "network")],
        "PyTorch · ONNX · FastAPI · React", 3, delay=5),
    "rag": cards.project(
        "~/ai/local-rag-chatbot", "LOCAL RAG", s.ROBOT, ORANGE,
        ["A chatbot over your documents", "that runs on your machine and", "quotes the line it used."],
        [("100%", "local by default"), ("11", "model sources"), ("357", "tests")],
        "FastAPI · Ollama · ONNX · SQLAlchemy", 1.4, delay=0),
    "telemetry": cards.project(
        "~/backend/telemetry", "TELEMETRY", s.PIN, BLUE,
        ["Simulates a fleet as its GPS", "trackers would report it, with", "real physics and faults."],
        [("10K", "vehicles"), ("20K", "packets a second"), ("8", "ms p95 delay")],
        "FastAPI · WebSocket · Pydantic · Docker", 1.6, delay=2.5),
}

STACK = {
    "backend": ("BACKEND", GREEN, [("python", "Python"), ("django", "Django"), ("fastapi", "FastAPI"),
                                   ("openjdk", "Java"), ("spring", "Spring"), ("celery", "Celery")]),
    "mobile": ("MOBILE", BLUE, [("flutter", "Flutter"), ("dart", "Dart"), ("firebase", "Firebase"),
                                ("revenuecat", "RevenueCat"), ("appstore", "App Store"), ("googleplay", "Play")]),
    "data": ("DATA", PURPLE, [("postgresql", "Postgres"), ("sqlite", "SQLite"), ("supabase", "Supabase"),
                              ("redis", "Redis"), ("posthog", "PostHog"), ("mixpanel", "Mixpanel")]),
    "ai": ("AI / ML", ORANGE, [("pytorch", "PyTorch"), ("tensorflow", "TensorFlow"), ("scikitlearn", "sklearn"),
                               ("opencv", "OpenCV"), ("huggingface", "HF"), ("langchain", "LangChain")]),
    "cloud": ("CLOUD", RED, [("docker", "Docker"), ("kubernetes", "K8s"), ("googlecloud", "GCP"),
                             ("nginx", "nginx"), ("linux", "Linux"), ("githubactions", "Actions")]),
    "front": ("FRONTEND", YELLOW, [("react", "React"), ("typescript", "TypeScript"), ("tailwindcss", "Tailwind"),
                                   ("astro", "Astro"), ("threedotjs", "Three.js"), ("vercel", "Vercel")]),
}

HEADINGS = {"missions": ("ACTIVE MISSIONS", BLUE), "scores": ("HIGH SCORES", ORANGE),
            "levels": ("SELECT LEVEL", GREEN),
            "demos": ("PLAYABLE DEMOS", PURPLE), "stack": ("INVENTORY", YELLOW), "city": ("COMMIT CITY", RED)}

DEMOS = {"nexus": ("NEXUS", "nightclub · React", YELLOW),
         "burdo": ("BURDO", "restaurant · React", ORANGE), "socios": ("SOCIOS", "coffee shop · Astro", BLUE)}


def write(path, content):
    path.parent.mkdir(exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"{path.relative_to(ROOT)}  {len(content) / 1024:.0f} KB")


def main():
    if "live" in sys.argv[1:]:
        for name, content in missions.build().items():
            write(ROOT / "dist" / f"{name}.svg", content)
        write(ROOT / "dist" / "city.svg", city.build(*city.fetch(USER)))
        return
    out = ROOT / "assets"
    write(out / "hero.svg", hero.build())
    for name, content in PROJECTS.items():
        write(out / f"card-{name}.svg", content)
    for i, (name, (title, color, items)) in enumerate(STACK.items()):
        write(out / f"stack-{name}.svg", cards.stack(f"~/inventory/{name}", title, color, items, i * .8))
    for name, (title, color) in HEADINGS.items():
        write(out / f"title-{name}.svg", cards.heading(title, color))
    for i, (name, (title, sub, color)) in enumerate(DEMOS.items()):
        write(out / f"demo-{name}.svg", cards.cartridge(title, sub, color, i * 1.5))
    write(out / "continue.svg", cards.continue_button())


if __name__ == "__main__":
    main()
