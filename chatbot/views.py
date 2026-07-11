from pathlib import Path

from django.conf import settings
from django.shortcuts import render

from .utils import extract_text
from .utils import chunk_text
from .utils import store_chunks
from .utils import retrieve
from .openrouter import ask_llm
from .models import QueryCache


def home(request):
    message = ""
    answer = ""
    question = ""
    docs = []
    context = ""

    if request.method == "POST":

        # ------------------------
        # Upload PDF
        # ------------------------
        if "pdf" in request.FILES:

            pdf = request.FILES["pdf"]

            upload_dir = Path(settings.MEDIA_ROOT) / "uploads"
            upload_dir.mkdir(parents=True, exist_ok=True)

            pdf_path = upload_dir / pdf.name

            with open(pdf_path, "wb+") as destination:
                for chunk in pdf.chunks():
                    destination.write(chunk)

            text = extract_text(pdf_path)

            chunks = chunk_text(text)

            store_chunks(chunks)

            message = (
                f"Uploaded successfully: {pdf.name} "
                f"({len(chunks)} chunks stored)."
            )

        # ------------------------
        # Ask Question
        # ------------------------
        elif "question" in request.POST:

            question = request.POST.get("question", "").strip()
            
            if question:
                docs = retrieve(question)
                context = "\n\n".join(docs)
                answer = ask_llm(context, question)
                
                if "couldn't find that information" in answer.lower():
                    cached_query = QueryCache.objects.filter(question__iexact=question).first()
                    if cached_query:
                        answer = cached_query.answer
                        docs = ["(Loaded from cache)"]
                        context = "(Loaded from cache)"
                else:
                    # Update or save to cache since API found info
                    cached_query = QueryCache.objects.filter(question__iexact=question).first()
                    if cached_query:
                        cached_query.answer = answer
                        cached_query.save()
                    else:
                        QueryCache.objects.create(question=question, answer=answer)
            else:
                message = "Please enter a valid question."

    return render(
        request,
        "index.html",
        {
            "message": message,
            "answer": answer,
            "question": question,
            "docs": docs,
            "context": context,
            "is_cached": True if "cached_query" in locals() and cached_query else False,
        },
    )