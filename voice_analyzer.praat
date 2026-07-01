# voice_analyzer.praat
# Usage: praat --run voice_analyzer.praat <wav_path>

form Analyze voice
    sentence wav_path ""
endform

if wav_path$ = ""
    exitScript("Usage: praat --run voice_analyzer.praat <wav_path>")
endif

# Read the audio file
sound = Read from file: wav_path$

# Get total duration
total_dur = Get total duration

# Extract filename without extension for object naming
base_name$ = wav_path$ - ".wav"

# Pitch settings
pitch_floor = 50
pitch_ceiling = 150

# Silence detection settings
silence_threshold = -35
min_silent_interval = 0.1
min_sounding_interval = 0.5

# Create TextGrid by detecting silences
selectObject: sound
textgrid = To TextGrid (silences): pitch_floor, 0.01, silence_threshold, min_silent_interval, min_sounding_interval, "silent", "sounding"

# Get the number of intervals in the sounding tier (tier 2 = sounding)
selectObject: textgrid
num_intervals = Get number of intervals: 1

# Print CSV header
writeInfoLine: "label,start,end,pitch,jitter,shimmer,hnr,cpps,spectral_slope"

segment_count = 0

for interval to num_intervals
    selectObject: textgrid
    label$ = Get label of interval: 1, interval
    if label$ = "sounding"
        segment_count = segment_count + 1
        start = Get start time of interval: 1, interval
        end = Get end time of interval: 1, interval
        mid = (start + end) / 2

        # Extract this segment
        selectObject: sound
        segment = Extract part: start, end, "rectangular", 1, "no"

        # --- Pitch ---
        selectObject: segment
        pitch = To Pitch: 0.0, pitch_floor, pitch_ceiling
        mean_pitch = Get mean: 0, 0, "Hertz"
        if mean_pitch = undefined
            mean_pitch = 0
        endif

        # --- PointProcess for jitter/shimmer ---
        selectObject: segment, pitch
        point = To PointProcess (cc)
        jitter = Get jitter (local): 0, 0, 0.0001, 0.02, 1.3
        if jitter = undefined
            jitter = 0
        endif
        selectObject: point, segment
        shimmer = Get shimmer (local): 0, 0, 0.0001, 0.02, 1.3, 1.6
        if shimmer = undefined
            shimmer = 0
        endif

        # --- HNR ---
        selectObject: segment
        harmonicity = To Harmonicity (cc): 0.01, pitch_floor, 0.1, 1.0
        mean_hnr = Get mean: 0, 0
        if mean_hnr = undefined
            mean_hnr = 0
        endif

        # --- CPPS ---
        selectObject: segment
        cepstrogram = To PowerCepstrogram: 60, 0.002, 5000, 50
        mean_cpps = Get CPPS: 1, 0.02, 0.0005, 60, 330, 0.05, "Parabolic", 0.001, 0.05, "Straight", "Robust"
        if mean_cpps = undefined
            mean_cpps = 0
        endif

        # --- Spectral slope ---
        selectObject: segment
        ltas = To Ltas: 100
        slope = Get slope: 0, 1000, 1000, 4000, "dB"
        if slope = undefined
            slope = 0
        endif

        # Output CSV line
        label$ = "segment_" + string$(segment_count)
        appendInfoLine: label$, ",", fixed$(start, 3), ",", fixed$(end, 3), ",", fixed$(mean_pitch, 3), ",", fixed$(jitter, 6), ",", fixed$(shimmer, 6), ",", fixed$(mean_hnr, 3), ",", fixed$(mean_cpps, 3), ",", fixed$(slope, 3)

        # Cleanup
        removeObject: ltas, cepstrogram, harmonicity, point, pitch, segment
    endif
endfor

if segment_count = 0
    exitScript("No sounding segments found. Check recording volume or silence detection settings.")
endif

removeObject: textgrid, sound
