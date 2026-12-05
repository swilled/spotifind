# SpotiFIND

[SpotiFIND GitHub repository](https://github.com/swilled/spotifind)

SpotiFIND recommends songs similar to a track you choose. It uses nine audio features and artist tags from Last.fm to rank tracks. It also uses the tracks you save to estimate how well recommendations fit your taste.

## 1. Set up and run the app

Download the [SpotiFIND Final Submission ZIP](https://github.com/swilled/spotifind/blob/main/SpotiFIND%20Final%20Submission.zip) and extract it to a writable folder. Open a terminal in the extracted `SpotiFIND` folder, then use **Python 3.12**. Internet access is needed to install packages. The dataset and tag cache are included, so running the app requires no API key or external account. A Last.fm API key is only needed to regenerate `cache.json`, which stores artist tags fetched from Last.fm. To get a key, sign in to Last.fm and choose **Get an API account** on the [Last.fm API page](https://www.last.fm/api).

**Windows (PowerShell)**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run scripts/main.py
```

**macOS or Linux**

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run scripts/main.py
```

Open the **Local URL** printed in the terminal. It usually opens automatically at http://localhost:8501. Keep the terminal open while testing. Press **Ctrl+C** there to stop the app.

## 2. Try the app

1. Open **Sign up**, enter a local test username and password, and click **Enter**. The app opens the **Recommender** page.
2. Select **Gorillaz**, then **Feel Good Inc.** The first recommendation should be **Dirty Harry**, with a match near 70%.
3. Move **Number of similar songs** to **10**. Select six distinct rows using the checkboxes in the recommendations table, then click **Save selected**. The **Saved Songs** page opens and shows the selected tracks.
4. Open **User Likes** in the sidebar. It displays saved-track features, ranks for the first holdout split, and a summary comparing the one-class SVM with a random ranking across 20 splits.
5. Return to **Recommender** to see the preference score alongside the match percentage. In **Saved Songs**, you can select a row and click **Remove Selected Songs**. Use **Logout** in the sidebar to return to the login screen.

The app creates `scripts/my_database.db` on first launch. Your local account and saved tracks persist across launches. If the app cannot find the dataset, cache, or logo, check that the ZIP was fully extracted and that its folder structure is intact.

## 3. Run the supporting code

Use the same virtual environment as above. In the commands below, use `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on macOS or Linux in place of `python` if the environment is inactive.

- **Command-line recommender.** Run `python scripts/similar_songs_demo.py` from the project folder. Enter `Gorillaz` and `Feel Good Inc.` at the prompts. It prints five recommendations.
- **Data audit.** Run `python -m pip install -r requirements-reproduction.txt`, then `python -m nbconvert --to html --execute notebooks/data_audit.ipynb`. Open the generated notebooks/data_audit.html in a web browser to see the counts and charts. The audit runs independently of the app. Its early similarity example uses six min-max scaled features.
## Last.fm API and the saved tag cache

The project uses Last.fm's `artist.getTopTags` endpoint to add musical style information to the nine audio features. The cache-building script requests tags for each uncached artist over HTTPS. It keeps tags with a Last.fm count of at least 20, filters out broad labels such as “seen live,” and saves the remaining lowercase tags in `cache.json` as a mapping from artist names to tag lists. The submitted cache covers all 2,074 artist labels. Some artists have empty tag lists.

Only the cache-building script uses the API key. It reads `API_KEY` from the environment or a local `.env` file. Keep real keys out of Git and the submission ZIP. The cache contains public tag data and no credentials. The script reports request failures without printing the request URL. The app reads the cache locally, so recommendations use the submitted snapshot without sending live API requests.

To regenerate the cache from the extracted ZIP, install `requirements-reproduction.txt`, set `API_KEY` to your own Last.fm API key, and run `python scripts/tags.py`. The script fills missing artists. For a full refresh, back up `cache.json` and move it out of the project folder before running the script. Current Last.fm tags can differ from the submitted snapshot and change recommendations.

## Methods and results

The recommender clips each audio feature at its 1st and 99th percentiles and standardizes it with a z-score. It weights loudness by 1.2, tempo by 0.7, and liveness by 0.5. A genre tag contributes an indicator of 2 when present and 0 when absent. Recommendations are ranked by Euclidean distance over this feature vector. The match percentage expresses distance relative to the median distance for the chosen track.

The preference model uses a one-class SVM trained on saved tracks. User Likes holds out 20% of those tracks in each of 20 splits and compares their rank percentiles against randomly scored candidates. The paper's reported numbers came from a collection of 25 saved songs. That collection is unavailable in this submission, so the walkthrough reproduces the evaluation procedure with your own saved tracks and yields different results.

## Files

| Path | Purpose |
| --- | --- |
| `Capstone Paper.pdf` | Group report with methods, results, limitations, and references |
| `scripts/main.py` | Streamlit entry point, login, and navigation |
| `scripts/similar_songs_app.py`, `scripts/saved_songs.py`, `scripts/user_likes.py`, `scripts/about.py` | App pages |
| `scripts/similar_songs_demo.py` | Similarity calculations shared by the app and command-line demo |
| `scripts/tags.py`, `scripts/project_paths.py` | Optional tag cache generation and shared file locations |
| `notebooks/data_audit.ipynb` | Data quality checks, exploratory plots, and early similarity example |
| `cleaned_dataset.csv`, `cache.json`, `static/` | Dataset, artist tag snapshot, and app logo |

The data comes from the [Spotify and YouTube dataset](https://www.kaggle.com/datasets/salvatorerastelli/spotify-and-youtube) and [Last.fm artist tags](https://www.last.fm/api/show/artist.getTopTags).
