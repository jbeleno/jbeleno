"""Draws every image of the profile README. Standard library only.

    python scripts/build.py          # assets/*.svg
    python scripts/build.py city     # dist/city.svg, from the live contribution calendar
"""
import sys
from pathlib import Path

from arcade import cards, city, hero
from arcade import sprites as s
from arcade.theme import BLUE, GREEN, ORANGE, PURPLE, RED, YELLOW

ROOT = Path(__file__).resolve().parent.parent
USER = "jbeleno"

PROJECTS = {
    "symmetry": cards.project(
        "~/now/symmetry", "SYMMETRY", s.DUMBBELL, BLUE,
        ["Product Engineer on a fitness app.", "Django backend, Flutter app,", "monetization and analytics."],
        [("1M+", "downloads"), ("4.8*", "rating"), ("200K+", "reviews")],
        "Django · Flutter · RevenueCat · PostHog", 1.4, True),
    "skillion": cards.project(
        "~/now/skillion", "SKILLION", s.TROPHY, YELLOW,
        ["Founding Engineer. An app that turns", "your habits into a game, and keeps", "working with no connection."],
        [("2", "app stores"), ("OFFLINE", "first"), ("MRR", "paying users")],
        "Flutter · Drift · Riverpod · Supabase", 1.6, True, 3),
    "parqueadero": cards.project(
        "~/backend/parqueadero", "PARKING", s.CAR, RED,
        ["Multi-tenant parking platform:", "live spots, plate recognition,", "e-invoicing and geo search."],
        [("160", "endpoints"), ("139", "tests"), ("YOLO", "plate OCR")],
        "Java 21 · Spring Boot 3 · PostGIS · STOMP", .5, delay=1),
    "residence": cards.project(
        "~/backend/residence", "RESIDENCE", s.TOWER, BLUE,
        ["SaaS for residential condos:", "billing, visitors, bookings and", "a RAG chatbot over the domain."],
        [("14+", "modules"), ("189", "tests"), ("RAG", "chatbot")],
        "FastAPI · SQLAlchemy 2 · pgvector · Gemini", 1.8, delay=2),
    "rosaline": cards.project(
        "~/backend/rosaline", "ROSALINE", s.CUPCAKE, PURPLE,
        ["E-commerce for a real bakery:", "catalog, cart, checkout, admin", "panel and audit log."],
        [("JWT", "roles"), ("E2E", "playwright"), ("VPS", "self-deployed")],
        "FastAPI · Alembic · React 19 · nginx", .9, delay=3),
    "commits": cards.project(
        "~/ai/commit-classifier", "COMMIT AI", s.BRANCH, GREEN,
        ["Classifies and writes commit", "messages from diffs. Local LLM", "+ RAG beats the baseline."],
        [("74%", "vs 71% baseline"), ("5", "local LLMs"), ("6", "agent tools")],
        "PyTorch · CodeBERT · Ollama · Streamlit", 1.2, delay=4),
    "lettuce": cards.project(
        "~/ai/lettuce-classifier", "LETTUCE AI", s.LETTUCE, GREEN,
        ["Reads the growth stage of", "hydroponic lettuce from a photo.", "API and dashboard included."],
        [("93.9%", "accuracy"), ("5", "models compared"), ("SWIN", "best model")],
        "PyTorch · TensorFlow · FastAPI · React", 3, delay=5),
    "rag": cards.project(
        "~/ai/local-rag-chatbot", "LOCAL RAG", s.ROBOT, ORANGE,
        ["A chatbot over your documents", "that runs on your machine:", "reranking, memory, hybrid search."],
        [("100%", "local"), ("5", "chunking modes"), ("0", "API tokens")],
        "FastAPI · LangChain · Ollama · ChromaDB", 1.4, delay=0),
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

HEADINGS = {"missions": ("ACTIVE MISSIONS", BLUE), "levels": ("SELECT LEVEL", GREEN),
            "demos": ("PLAYABLE DEMOS", PURPLE), "stack": ("INVENTORY", YELLOW), "city": ("COMMIT CITY", RED)}

DEMOS = {"arterial": ("ARTERIAL", "anatomy atlas", RED), "nexus": ("NEXUS", "Three.js nightclub", YELLOW),
         "burdo": ("BURDO", "restaurant · GSAP", ORANGE), "socios": ("SOCIOS", "coffee shop · Astro", BLUE)}


def write(path, content):
    path.parent.mkdir(exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"{path.relative_to(ROOT)}  {len(content) / 1024:.0f} KB")


def main():
    if "city" in sys.argv[1:]:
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
