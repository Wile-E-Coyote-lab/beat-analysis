BANDLAB BEAT ANALYSIS RUNBOOK
=============================

GOAL
Get the BPM, key, and sections of your beat as text, then paste that text
into the Claude chat so we can build the song around it.

WHY THIS WAY
Claude cannot open private BandLab pages and cannot hear audio. Claude CAN
read text. So we turn the audio into text using a script.
ytdl-core is not used: it only downloads from YouTube, not BandLab.

YOU NEED
- The beat's audio file (WAV or MP3) exported from BandLab
- A free GitHub account (for Codespaces)
- The file analyze.py (provided with this runbook)


PART 1: EXPORT FROM BANDLAB
---------------------------
1. Open your project in BandLab Studio.
2. Open the project menu (the three dots or the menu icon).
3. Choose Download, then pick the mixdown / audio option.
   WAV is best. MP3 also works.
4. If you only want the beat to analyze, download it by itself.
5. If there is no download option, the beat is not exportable
   (for example it belongs to someone else). In that case use
   PART 4 instead.

Note: menu names vary by app version and plan. If you can't find it,
screenshot your menu and send it to Claude.


PART 2: SET UP CODESPACES (one time, about 5 minutes)
-----------------------------------------------------
1. Go to github.com and sign in.
2. Create a new repository (any name, for example "beat-analysis").
   Tick "Add a README file".
3. On the repository page, tap the green "Code" button.
4. Choose the "Codespaces" tab, then "Create codespace on main".
5. Wait for the editor to load in your browser.

On a phone, request the desktop site in your browser for an easier time.


PART 3: RUN THE ANALYSIS
------------------------
1. In the Codespaces file list, upload BOTH files:
   - your audio file (example: beat.wav)
   - analyze.py
   (Drag and drop, or right-click the file list area and choose Upload.)

2. Open the Terminal (menu: Terminal > New Terminal).

3. Install the tools. Copy and paste these two lines, one at a time:

   pip install librosa soundfile

   sudo apt-get update && sudo apt-get install -y ffmpeg

   (ffmpeg is only needed for MP3 and similar. Skip it for WAV.)

4. Run the script, using your real file name:

   python analyze.py beat.wav

5. The output looks like this:

   === ANALYSIS: beat.wav ===
   Length: 2:14.00
   Tempo estimate: 140.0 BPM (could really be 70.0 or 280.0, check by ear)
   Key guesses (best first):
     C minor (confidence 0.94)
     ...
   Sections (loudness 0-10):
     1. 0:00.00 - 0:16.00   loudness 4.0
     ...
   === END ===

6. Select everything from "=== ANALYSIS" to "=== END ===", copy it, and
   paste it into the Claude chat.

IF SOMETHING FAILS
- "No such file": the file name in the command must match exactly.
  Type "ls" in the terminal to list files.
- MP3 will not load: run the ffmpeg install line above, or export WAV.
- pip not found: try "pip3" in place of "pip" and "python3" in place of
  "python".
- Copy the exact error message and paste it to Claude.


PART 4: IF YOU CANNOT EXPORT THE AUDIO
--------------------------------------
Send Claude these by typing or screenshot:
- BPM and key shown on the beat page
- Genre tags
- The names of the loops or instruments
- A description of the sound (drums, bass, melody, mood)
That is enough to plan lyrics, structure, and layers.


HOW TO READ THE RESULTS
-----------------------
- Tempo can come out at half or double the real speed. Tap along to the
  beat and pick whichever feels right.
- Key is a best guess. Confidence above about 0.8 is usually reliable.
  If the top two guesses are close, tell Claude both.
- Sections are rough. Use them as a starting point for intro, verse,
  hook, and so on, and adjust by ear.

NEXT STEP
Paste the results into the chat. Claude can then suggest a song structure,
chord ideas that fit the key, a topline melody, and lyrics.
