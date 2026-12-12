# LinkedIn Post Generator

A Streamlit prototype for drafting LinkedIn posts from a topic, length, language, and examples of existing posts.

## What it does

- Lets you choose a topic, short/medium/long length, and English or Hinglish.
- Uses up to two matching example posts in the generation prompt.
- Calls Groq through LangChain and displays the draft in Streamlit.
- Includes a preprocessing script that extracts post metadata and combines similar tags.

## Status

Learning prototype. Raw example posts are included, but `data/processed_posts.json` must be generated before the app can start. There is no dependency manifest or automated test suite. The interface credits Codebasics.

## Getting started

You need Python, access to Groq, and these packages used by the source: Streamlit, pandas, python-dotenv, langchain-groq, and langchain-core. Dependency versions are not pinned.

```bash
git clone https://github.com/wtfashwin/Linkedin-Post-Generator.git
cd Linkedin-Post-Generator
python -m pip install streamlit pandas python-dotenv langchain-groq langchain-core
```

Create a local `.env` file containing your own `GROQ_API_KEY` and keep it out of Git. `llm_helper.py` uses `openai/gpt-oss-120b` unless you set `GROQ_MODEL` in `.env`. Groq retires model ids from time to time (see its [deprecations page](https://console.groq.com/docs/deprecations)); if a request fails with a model error, set `GROQ_MODEL` to a current id. Groq calls need network access and may incur provider charges.

From the repository root:

```bash
python preprocess.py
streamlit run main.py
```

Preprocessing reads `data/raw_posts.json` and writes `data/processed_posts.json`. Then choose a topic, length, and language in the app and click **Generate**. Review the draft before publishing it; this app does not publish to LinkedIn.

## Source guide

- `main.py` — Streamlit interface.
- `post_generator.py` — prompt and example selection.
- `few_shot.py` — filtering and length categories.
- `preprocess.py` — metadata extraction and tag normalization.
- `llm_helper.py` — Groq model configuration.

## Checks and limitations

No automated test command is defined. Output depends on the example data and external model. Provider/model availability needs checking before use.

## License

No license file is included. The Codebasics credit in the interface is retained.
