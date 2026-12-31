# Eleven Python projects

Run the commands from the repository root after installing `requirements.txt`.
The examples below include a normal run and a case that can expose a mistake.

| Day | Run | Try this | Watch for |
| --- | --- | --- | --- |
| [8](day_8/main.py) | `python day_8/main.py` | Enter `19 % 4`, then `5 / 0`, then `q`. | The second operation fails gracefully. The parser expects spaces around the operator. |
| [26](day_26/main.py) | `python day_26/main.py` | Give a name and enter `12:00`. Try `11:59` next time. | Noon belongs to the afternoon. An empty time uses the local clock. |
| [39](day_39/main.py) | `python day_39/main.py` | Enter `2`, then `3`, then `q`. | The prize is ₹200. Invalid options retry the same question. |
| [47](day_47/main.py) | `python day_47/main.py` | Choose `e`, enter `I am learning`, then decode the output with `d`. | Random padding changes the encoded text each time. Compare the restored sentence. This puzzle provides no confidentiality. |
| [63](day_63/main.py) | `python day_63/main.py` | Play a few rounds with snake, water or gun. Enter `q` to see totals. | Score draws separately. Test all nine move pairs directly in the unit tests. |
| [67](day_67/main.py) | `python day_67/main.py` | Enter `add Python`, `borrow Python`, `find py`, `return Python`, `list`, then `q`. | Titles are case-insensitive. This catalog lasts for one session. |
| [75](day_75/main.py) | `python day_75/main.py --demo` | Inspect the sorted file order. Omit the flag for a folder prompt. | The real run requires `RENAME` to confirm. See the file notes below. |
| [82](day_82/main.py) | `python day_82/main.py --demo` | Compare the two page widths. Omit the flag to enter paths one per line, a blank line, then a new output path. | The merger keeps input order. Existing output files are protected. |
| [88](day_88/main.py) | `python day_88/main.py Priyansh Asha` | Omit names for a comma-separated prompt. Add `--speak` to use local speech. | Preview spelling first. Speech needs pyttsx3 and a working system voice. |
| [93](day_93/main.py) | `python day_93/main.py sports` | Try `python` and a topic with no matches. Omit the topic for a prompt. | Sample data is offline. Live mode sends the topic to NewsAPI and requires NEWS_API_KEY in the environment. |
| [99](day_99/main.py) | `python day_99/main.py --interactive` | Choose 1 second and 3 reminders. | Intervals are seconds. Ctrl+C stops a waiting timer. |

## Working with files

Use a disposable folder first. The organizer processes regular files in one
directory, skips symlinks and requires a filesystem that supports hard links.
It stops if a target already exists. It applies changes one file at a time, so
an interruption can leave part of a batch renamed. Keep a backup of important files.

The merger builds the result in memory before creating the output. Start with
small, unencrypted PDFs. The demo creates two blank pages in memory.

## Testing a change

Run `python -m unittest tests.test_projects -v` after editing a solution.
For example, edit the greeting cutoff to include 12 in the morning and run
the boundary test. Restore the cutoff after seeing which input failed.
