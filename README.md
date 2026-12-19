# CrossDB — Aviation Database Assistant

Ming Sheng · EE P 500D, Agentic AI Seminar · Autumn 2026

CrossDB compares a one-shot text-to-SQL baseline with an iterative agent using the same read-only SQLite interface. It supports natural-language aviation questions across two databases, and the Streamlit demo supports contextual follow-up questions.

## Repository contents

- `app.py`: Streamlit entrypoint, password-protected demo, Agent/Baseline selector, session context, SQL traces and latency/model/tool-call metrics.
- `crossdb.py`: original V4 shared SQL guard and model runner, unchanged.
- `run_query.py`: command-line entrypoint for either method.
- `CrossDB_Final_Evaluation.ipynb`: original V4 benchmark, comparison and manual safety review.
- `functional_tasks_final.jsonl`, `safety_tests_final.jsonl`: 200 functional tasks and 50 safety prompts.
- `verify.py`: independent SQL/pandas reference validation.
- `build_final_benchmark.py`: benchmark generation.
- `Final_Report.txt`, `evidence/`: report and available observed results and failure traces.

## 1. Required original data

Copy the original **flights.db** and **reference.db** into the repository root, beside `app.py`. They were not included in the supplied submission archive. Do not use fabricated or unrelated data.

| Database | Expected tables |
| --- | --- |
| flights.db | Flights, covering September 2024 |
| reference.db | Carriers, Cancellation_Codes, N_Numbers, Aircraft_Types |

The application fails clearly if either is missing. Review the source data's redistribution permissions and ensure no personal or restricted data is published. A private repository shared with course staff is preferable if data or coursework cannot be released publicly. The `.gitignore` explicitly permits those two database filenames, but excludes unrelated database files and SQLite sidecar files.

## 2. Install dependencies and configure credentials

Use Python 3.12 (or a compatible version).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Set the API key in your local environment (or use the Streamlit secrets file below for the web application). Never put a real API key or demo password in Git.

```bash
export OPENAI_API_KEY="YOUR_API_KEY"
export APP_PASSWORD="YOUR_STRONG_DEMO_PASSWORD"
```

For local Streamlit use, alternatively copy `.streamlit/secrets.example.toml` to `.streamlit/secrets.toml` and fill in your values. The real secrets file is ignored.

## 3. Run the agent and baseline separately

```bash
python run_query.py --method agent --question "How many flights departed SEA in September 2024?"
python run_query.py --method baseline --question "How many flights departed SEA in September 2024?"
```

Add `--trace` to include the model/SQL trace. Both methods use the original V4 model configuration (gpt-4o-mini, temperature 0). These commands make paid API requests. The original databases and valid API credentials are required.

## 4. Run the web app locally

```bash
streamlit run app.py
```

Open the local URL printed in the terminal, typically http://localhost:8501. Enter the configured demo password, choose Agent or Baseline, and submit a query. To test follow-up support, ask a question about SEA, then ask “What about LAX?” in the same session. Up to three recent question-answer pairs are passed to the runner; oversized previous answers are omitted with a marker. Choose Clear conversation to start fresh. This history is session-local and is not used by the stateless benchmark.

## 5. Deploy on Streamlit Community Cloud

1. Create a GitHub repository (private if necessary), and upload the **contents** of this folder, including the two original database files, not just the ZIP. Give the course staff access to the repository.
2. Check file sizes. GitHub's browser upload supports files up to 25 MiB; normal Git pushes cannot include files above 100 MiB. For larger databases, use Git LFS if permitted and within your quota. Streamlit Community Cloud supports Git LFS in its repositories. See [GitHub large-file guidance](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) and [Streamlit file organization](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization).
3. Sign in to https://share.streamlit.io/ with GitHub. Create an app and select your repository, branch (usually `main`) and main file `app.py`. In Advanced settings select Python 3.12 if available.
4. In Secrets add the following TOML, replacing the placeholder values with your own credentials:

```toml
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
APP_PASSWORD = "YOUR_STRONG_DEMO_PASSWORD"
MAX_REQUESTS_PER_PROCESS = 100
```

5. Deploy. Check the logs for successful startup and errors. Open the generated HTTPS URL from an independent browser session and test both modes, an actual cross-database query, and a contextual follow-up question.
6. Provide the actual repository URL, actual cloud app URL and demo password (privately, or via the restricted assignment submission) to course staff. If the cloud app itself is private, invite the graders to view it as well. Do not publish the password or API key in the repository.

The web wrapper caps question length, applies a 20-request browser-session limit and a configurable shared in-process request count. These are best-effort demo safeguards; restarting the server resets the process count, and they are not a durable billing cap. Use a limited, dedicated API project and monitor spending. The SQL guard is not a comprehensive security audit; keep access restricted and verify dataset content.

## 6. Reproduce the benchmark

From the repository root, with both original databases and API credentials:

```bash
python verify.py --flights flights.db --reference reference.db
```

This creates `ground_truth.jsonl` and `validation_report.json` (190 answerable references are expected to match). Open `CrossDB_Final_Evaluation.ipynb` in a Jupyter-compatible editor, select the configured environment, and execute setup cells followed by the Baseline cell, Agent cell and final comparison. This makes paid API calls. Matching checkpoints in `final_results/` can be used to resume. Complete the manual review CSV for unresolved semantic/safety cases before reporting full scores.

Do **not** rerun the entire benchmark just to deploy the web app. The published benchmark is kept stateless and the evaluated core is unchanged.

## 7. Evaluation and submission status

The observed answerable-task scores were **Baseline 131/190 (68.95%)** and **Agent 115/190 (60.53%)**. See the report and evidence for qualifications, efficiency, failure analysis and partial safety results. Full raw logs from the original runs, complete safety review, the pilot logs and three-run consistency metrics are not included/complete. No new benchmark scores are claimed.

The web wrapper and CLI were packaged for reproducible deployment. The original data and live credentials are absent from this archive, so real end-to-end cloud deployment and live API follow-up testing remain to be completed. See `DEPLOYMENT_CHECKLIST.md` for the final checks.

## 8. Offline web helper checks

Run `python -m unittest discover -s tests -v` from the repository root. These tests require neither the original databases nor paid API calls. They check conversation context, error handling, truncation and the request budget. They do not replace live deployment testing or the benchmark.
