"""Settings for Money Maker 911 renders. Everything a user can edit lives here."""
from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from pathlib import Path

APP_NAME = "Money Maker 911"
CREDIT = "made by TeamRealHackers"
VERSION = "0.28.0"

# Soft, non-neon palettes. Each: background top, background bottom, container, text, tier colors
PALETTES: dict[str, dict] = {
    "Candy": {
        "bg_top": "#FDE2E4", "bg_bottom": "#E2ECE9", "container": "#5B5F97", "text": "#2B2D42",
        "tiers": ["#FFB5A7", "#FCD5CE", "#F8EDEB", "#F9DCC4", "#FEC89A", "#B5E2FA",
                  "#90DBF4", "#A3C4F3", "#CFBAF0", "#F1C0E8", "#FFD6A5", "#CAFFBF"],
    },
    "Forest": {
        "bg_top": "#283618", "bg_bottom": "#1B2412", "container": "#DDA15E", "text": "#FEFAE0",
        "tiers": ["#FEFAE0", "#E9EDC9", "#CCD5AE", "#A3B18A", "#588157", "#DDA15E",
                  "#BC6C25", "#E76F51", "#F4A261", "#E9C46A", "#2A9D8F", "#FFD166"],
    },
    "Ocean": {
        "bg_top": "#0B2545", "bg_bottom": "#13315C", "container": "#EEF4ED", "text": "#EEF4ED",
        "tiers": ["#E0FBFC", "#C2DFE3", "#9DB4C0", "#8DA9C4", "#5C6B73", "#F2CC8F",
                  "#E07A5F", "#81B29A", "#F4F1DE", "#3D405B", "#FFB4A2", "#FFD166"],
    },
    "Sunset": {
        "bg_top": "#3D348B", "bg_bottom": "#191334", "container": "#F7B801", "text": "#FFFFFF",
        "tiers": ["#F7B801", "#F18701", "#F35B04", "#E5989B", "#B5838D", "#6D6875",
                  "#FFCDB2", "#FFB4A2", "#7678ED", "#A0C4FF", "#FDFFB6", "#FFADAD"],
    },
    "Mono": {
        "bg_top": "#F5F5F5", "bg_bottom": "#DADADA", "container": "#222222", "text": "#111111",
        "tiers": ["#FFFFFF", "#EEEEEE", "#DDDDDD", "#CCCCCC", "#BBBBBB", "#AAAAAA",
                  "#999999", "#888888", "#777777", "#555555", "#333333", "#111111"],
    },
    "Mint": {
        "bg_top": "#D8F3DC", "bg_bottom": "#95D5B2", "container": "#1B4332", "text": "#081C15",
        "tiers": ["#FFFFFF", "#F1FAEE", "#B7E4C7", "#74C69D", "#52B788", "#40916C",
                  "#FFE66D", "#FF6B6B", "#4ECDC4", "#F7FFF7", "#FFB703", "#FB8500"],
    },
}

SHAPES = ["circle", "hexagon", "octagon", "square", "heart", "star", "triangle", "pentagon", "diamond",
          "rounded", "custom"]
BG_MODES = ["palette", "solid", "gradient", "image", "video"]
SIZE_CURVES = ["exponential", "linear", "custom"]
PARTICLE_STYLES = ["dots", "squares", "stars", "sparks", "rings", "confetti"]
SOUND_MODES = ["single", "per_tier"]
SOUND_STRATEGIES = ["pitch_up", "sorted"]
TEXT_ALIGNS = ["center", "left", "right"]
IMAGE_FITS = ["smart", "center", "top", "fit"]          # how a picture is cropped into a round ball
CUTOUT_STYLES = ["disc", "sticker", "circle"]           # cut-out on a tier disc | free sticker | fills the ball

# Length presets (button label -> max seconds before the run stops; +end hold = final length)
LENGTH_PRESETS = {"15s": 13.0, "30s": 28.0, "45s": 43.0, "60s": 58.0}

# Ready-made emoji tier sets (smallest first). Any emoji works; these ship offline.
EMOJI_SETS = {
    "Fruit": ["🍒", "🍓", "🍇", "🍋", "🍊", "🍎", "🍐", "🍑", "🍍", "🍈", "🍉"],
    "Animal": ["🐭", "🐱", "🐶", "🦊", "🐼", "🐻", "🐯", "🦁", "🐘", "🐳", "🐳"],
    "Planet": ["⭐", "🌑", "🌙", "🌍", "🪐", "☀️", "☀️", "☀️", "☀️", "☀️", "☀️"],
    "Food": ["🍪", "🍩", "🍕", "🍔", "🍎", "🍉", "🍍", "🥥", "🍈", "🍑", "🍇"],
    "Meme": ["💀", "😂", "🗿", "🔥", "💎", "⚽", "🏀", "🍕", "🍔", "🪐", "☀️"],
}

MIN_TIERS, MAX_TIERS = 3, 15
FPS_CHOICES = [24, 25, 30, 48, 50, 60, 90, 120]
RESOLUTIONS = {"720p": (720, 1280), "1080p": (1080, 1920), "1440p": (1440, 2560), "4k": (2160, 3840)}
QUALITIES = {"max": 14, "high": 17, "balanced": 20, "small": 24}   # x264-style CRF (v0.6: one step sharper)
CODECS = ["h264", "h265"]
ENCODERS = ["auto", "cpu", "nvidia", "intel", "amd"]
FORMATS = ["mp4", "mov"]
AUDIO_BITRATES = [128, 160, 192, 256, 320]

IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp")

HOOKS = [
    "Will it reach the Final Form?",
    "Can it make the biggest one?",
    "Wait for the last merge...",
    "Bet it won't make it",
    "Watch them merge",
    "How far will it go?",
]


# Satisfying Myinstants keywords used when "auto sounds" has no keyword of its own.
SATISFYING_KEYWORDS = ["pop", "bubble pop", "boing", "bloop", "water drop", "plop", "ding", "pluck",
                       "xylophone", "click"]

# Knobs the batch factory can randomize per video (GUI shows these as checkboxes).
RANDOM_KNOBS = {
    "palette": "Palette", "shape": "Container shape", "hook": "Hook text", "spin": "Spin",
    "drop_interval": "Drop interval", "gravity": "Gravity", "bounce": "Bounciness", "friction": "Friction",
    "ball_size": "Ball size", "tiers": "Number of tiers", "background": "Background gradient",
    "particles": "Particle style", "container_color": "Container colour", "sound_keyword": "Sound keyword",
}
DEFAULT_RANDOM_KNOBS = ["palette", "shape", "hook", "spin", "drop_interval"]


MODES = ["merge", "escape", "glorp", "breaker", "glass", "ghost", "rhythmic", "accumulate", "drawer", "tower", "battle", "weapon", "plinko", "race", "flip", "snake", "chain", "countdown", "colorsort", "voting",
         "bowling", "stacker", "bubble", "hole", "zoom", "orbit3d"]
WEAPON_TYPES = ["sword", "spear", "mace", "mixed"]
MODE_HOOKS = {"merge": "Will it reach the Final Form?", "escape": "Can it escape all 8 rings?",
              "glorp": "Can the countdown reach zero?", "breaker": "Can it break every brick?", "glass": "Will the glass hold?",
              "ghost": "Can the ghost escape the dark?", "rhythmic": "Can the ball play the whole song?",
              "accumulate": "Can it reach 100 balls?", "drawer": "Can it paint the whole picture?",
              "tower": "How many floors will break?", "battle": "Who wins the battle?",
              "weapon": "Who survives?", "plinko": "Can it reach the jackpot?", "race": "Who wins the race?", "flip": "Can gravity survive?", "snake": "How long can it get?", "chain": "Can one pop clear them all?", "countdown": "Who survives the countdown?", "colorsort": "Can it sort every colour?", "voting": "Who gets your vote?",
              "bowling": "Can it bowl a STRIKE?", "stacker": "How high can the tower go?", "bubble": "Can it pop every bubble?", "hole": "Can the hole eat them all?", "zoom": "How deep do the stairs go?",
              "orbit3d": "Can it clear every ring in 3D?"}
BREAKER_PATTERNS = ["full", "pyramid", "diamond", "heart", "checker", "stripes"]


@dataclass
class MergeConfig:
    """Settings for every mode (the name stays for old presets / imports). mode picks the game."""
    mode: str = "merge"                # merge | escape | glorp | breaker | glass | ghost | rhythmic | accumulate | drawer | tower | battle | weapon | plinko | race | flip | snake | chain | countdown | colorsort | bowling | stacker | bubble | hole | zoom
    # video
    width: int = 1080
    height: int = 1920
    fps: int = 60
    max_seconds: float = 58.0          # video seconds before the run stops ("So close...")
    end_hold_seconds: float = 2.0      # how long the Final Form ending stays on screen
    until_finished: bool = False       # ignore max_seconds and keep going until Final Form (hard cap 180 s)
    # look
    palette: str = "Candy"
    container_shape: str = "circle"
    container_points: list = field(default_factory=list)   # custom shape: [[x, y], ...] in -1..1 (y down)
    container_radius: int = 470
    container_thickness: int = 18
    container_y: float = 0.53          # container centre, fraction of the height
    container_color: str = ""          # "" = palette colour
    container_glow: float = 0.0        # 0..1
    container_glow_color: str = ""     # "" = container colour
    container_spin: float = 0.0        # degrees per second, 0 = still, negative = counter-clockwise
    spin_wobble: float = 0.0           # extra +/- degrees per second, swinging back and forth
    spin_wobble_period: float = 4.0    # seconds per swing
    # background
    bg_mode: str = "palette"           # palette | solid | gradient | image | video
    bg_colors: list = field(default_factory=list)   # solid: 1 colour, gradient: 2-3 colours
    bg_angle: float = 90.0             # gradient angle in degrees (90 = top to bottom)
    background_image: str = ""         # image file (bg_mode image, or any mode when set — legacy)
    background_video: str = ""         # looping video file (bg_mode video)
    bg_dim: int = 70                   # 0..255 darkening over image / video backgrounds
    show_tier_labels: bool = True
    show_progress: bool = True         # tier strip under the hook
    # balls
    ball_scale: float = 1.0            # multiplies every ball size
    size_curve: str = "exponential"    # exponential (growth^tier) | linear | custom
    tier_sizes: list = field(default_factory=list)  # custom radii per tier (px)
    auto_fit: bool = True              # adjust growth so the Final Form always fits the container
    ball_outline: int = 0              # outline width in px (0 = default rim)
    ball_outline_color: str = ""       # "" = darker tier colour
    ball_shadow: float = 0.0           # 0..1 drop shadow under balls
    ball_glow: float = 0.0             # 0..1 soft glow around balls
    ball_highlight: float = 0.5        # 0..1 glossy highlight (top-left light)
    ball_inner_shadow: float = 0.25    # 0..1 3D shading toward the lower-right rim
    ball_rim: float = 0.06             # rim around picture balls, fraction of the radius (0 = no rim)
    image_fit: str = "smart"           # smart (centre on the subject) | center | top | fit (whole picture)
    image_zoom: float = 1.0            # 1 = picture fills the ball, 2 = zoom in 2x on the subject
    cutout_style: str = "disc"         # cut-outs: disc (sticker on a tier disc) | sticker (no circle) | circle
    # particles + juice
    particle_amount: float = 1.0       # 0 = off, 1 = normal, 3 = a lot
    particle_style: str = "dots"
    particle_colors: list = field(default_factory=list)  # "" / empty = tier colour
    particle_speed: float = 1.0
    particle_gravity: float = 900.0
    shake_strength: float = 0.0        # px of screen shake on merges (0 = off)
    shake_min_tier: int = 3            # only merges into this tier (1-based) or above shake
    combo_popups: bool = True          # "x3 COMBO!" when merges chain quickly
    combo_window: float = 0.5          # a merged ball merging again within this many seconds = chain
    combo_min: int = 3                 # smallest chain that gets a popup
    tier_banners: bool = True          # "NEW: Tier 6!" banner when a new tier is reached
    banner_min_tier: int = 4           # first tier (1-based) that gets a banner
    slowmo_final: bool = True          # slow motion on the final merge
    slowmo_factor: float = 0.3         # sim speed during slow motion
    slowmo_seconds: float = 1.2        # video seconds of slow motion
    near_miss: bool = True             # tension: "ALMOST..." + random pause before the last merge
    near_miss_chance: float = 0.6      # 0..1 chance of a dramatic pause when one tier away
    show_progress_bar: bool = False    # bar filling toward the Final Form
    progress_bar_y: float = 0.955      # fraction of the height
    progress_bar_color: str = ""       # "" = text colour
    # text (font_path is the default font for every text)
    theme_name: str = "Fruit"
    hook: str = "Will it reach the Final Form?"
    hook_size: int = 64
    hook_color: str = ""               # "" = palette text colour
    hook_y: float = 0.078              # fraction of the height
    hook_font_path: str = ""
    show_counter: bool = False         # merge counter text
    counter_text: str = "{merges} merges"   # {merges} {tier} {tiers} {time} {combo}
    counter_size: int = 44
    counter_color: str = ""
    counter_y: float = 0.80
    counter_font_path: str = ""
    watermark: str = ""
    watermark_size: int = 34
    watermark_color: str = ""
    watermark_y: float = 0.91
    watermark_opacity: int = 150
    watermark_font_path: str = ""
    final_text: str = "FINAL FORM!"
    final_text_size: int = 120
    final_text_color: str = ""
    final_text_y: float = 0.83
    fail_text: str = "So close..."
    near_miss_text: str = "ALMOST..."
    combo_text: str = "x{n} COMBO!"
    banner_text: str = "NEW: {name}!"
    font_path: str = ""                # optional .ttf for all text
    # gameplay
    tiers: int = 9                     # "forms": any number from MIN_TIERS to MAX_TIERS (3-15)
    base_radius: float = 20.0
    growth: float = 1.414
    spawn_interval: float = 0.18       # seconds between drops
    spawn_jitter: float = 0.2          # +/- random fraction on the interval
    drop_speed: float = 120.0          # px/s downward speed of a new drop
    spawn_max_tier: int = 4            # random spawn tier upper bound (exclusive of final)
    fill_cap: float = 0.8              # stop dropping when the container is this full
    gravity: float = 1800.0
    bounce: float = 0.15
    friction: float = 0.5
    speed: float = 1.0                 # sim speed multiplier
    # assets
    tier_images: list[str] = field(default_factory=list)   # one image per tier (optional)
    tier_names: list[str] = field(default_factory=list)    # labels per tier (optional)
    tier_image_folder: str = ""        # folder of images, sorted by name = tier order (overrides tier_images)
    tier_colors: list[str] = field(default_factory=list)   # custom hex per tier ("" = palette colour)
    tier_emojis: list[str] = field(default_factory=list)   # emoji per tier ("" = number/name)
    export_thumbnail: bool = True      # save a .jpg thumbnail next to every video
    ai_cutout: bool = False            # remove image backgrounds (AI model or quick flat-bg cut)
    cutout_model: str = "isnet-general-use"   # birefnet-general | isnet-general-use | u2net | quick
    cutout_outline: bool = True        # white sticker outline around cut-outs
    reject_text: bool = False          # skip tier images that contain text (meme captions, watermarks)
    # sound
    sound_path: str = ""               # any sound (Myinstants etc). Empty = built-in pop
    sound_volume: float = 0.8
    tier_sounds: list[str] = field(default_factory=list)   # sound per tier ("" = sound_path)
    tier_semitones: list = field(default_factory=list)     # pitch per tier in semitones (null = auto)
    pitch_step: float = 1.6            # auto pitch: semitones higher per tier
    pitch_jitter: float = 0.0          # random +/- semitones per hit
    drop_sound: str = ""               # "" = same as merge sound
    final_sound: str = ""              # "" = same as merge sound
    drop_pitch: float = -4.0           # semitones added for drops
    final_pitch: float = 7.0           # semitones added for the Final Form
    drop_volume: float = 0.35          # relative to sound_volume
    final_volume: float = 1.3
    auto_sounds: bool = False          # fetch sounds from Myinstants at render time
    auto_sound_keywords: str = ""      # comma separated, "" = built-in satisfying list
    auto_sound_strategy: str = "sorted"   # pitch_up (one sound, pitched up per tier) | sorted (several, low->high)
    auto_sound_count: int = 4          # different sounds for "sorted"
    auto_sound_separate: bool = True   # pick separate drop / final sounds too
    auto_drop_keyword: str = ""        # e.g. "click" ("" = shortest clip of the main search)
    auto_final_keyword: str = ""       # e.g. "vine boom" ("" = top tier sound, pitched up)
    music_path: str = ""               # optional background music (off by default)
    music_volume: float = 0.25
    drop_sounds: bool = True           # quiet sound on every drop (merges always make a sound)
    # export
    export_resolution: str = "1080p"   # 720p | 1080p | 1440p | 4k (always 9:16)
    export_quality: str = "high"       # max | high | balanced | small
    export_codec: str = "h264"         # h264 (plays everywhere) | h265 (smaller files)
    export_encoder: str = "auto"       # auto | cpu | nvidia | intel | amd
    export_format: str = "mp4"         # mp4 | mov
    export_audio: bool = True          # False = silent video
    audio_bitrate: int = 192           # kbps
    open_folder_after: bool = False
    # 🔵 Glorp Countdown: separated audio-reactive portrait arcs driven by any uploaded song.
    # The mode intentionally has its own visual language rather than inheriting the palette / merge look.
    glorp_rings: int = 96              # separated hairline rings; the gap, not density, carries the motion
    glorp_counter_start: int = 960     # the large centre counter, reaches exactly 0
    glorp_duration: float = 49.0       # fallback duration when no song is attached
    glorp_follow_song: bool = True     # use the uploaded song length (capped at 180 s)
    glorp_center_y: float = 0.505      # centred portrait framing from the visual reference
    glorp_inner_radius: float = 225.0
    glorp_outer_radius: float = 1050.0 # the field runs beyond the portrait edges
    glorp_ring_thickness: float = 1.25
    glorp_gap_deg: float = 34.0        # each ring has a readable opening
    glorp_gap_jitter: float = 4.0       # slight width variation, not random placement
    glorp_gap_angle_deg: float = 120.0  # opening axis in renderer coordinates (visible outer edge is upper-left)
    glorp_gap_spread_deg: float = 60.0   # the opening sweeps from upper-left toward the inner top
    glorp_gap_wobble_deg: float = 9.0   # controlled irregularity along that wedge
    glorp_spin: float = 18.0           # inner ring degrees / second
    glorp_spin_step: float = 0.018
    glorp_alternate: bool = True
    glorp_ball_radius: float = 16.0
    glorp_ball_speed: float = 720.0
    glorp_gravity: float = 1350.0
    glorp_bounce: float = 0.92
    glorp_ring_glow: float = 0.42
    glorp_ring_brightness: float = 0.93
    glorp_visualizer: float = 0.68     # overall audio response
    glorp_gap_wave: float = 0.58       # jagged waveform only around gap lips
    glorp_wave_points: int = 12
    glorp_ball_glow: float = 1.0
    glorp_trail: int = 15
    glorp_core_radius: float = 210.0
    glorp_counter_size: int = 108
    glorp_counter_color: str = "#F5F8FF"
    glorp_watermark: str = "glorpsim"
    glorp_watermark_seconds: float = 2.8
    glorp_watermark_y: float = 0.465
    glorp_final_text: str = "which song next?"
    glorp_final_y: float = 0.88
    glorp_particle_amount: float = 1.0
    glorp_auto_clear: bool = True     # assist keeps every song / seed winnable
    glorp_big_drop_at: float = 0.59   # fraction of the song: the chorus-sized cascade
    # 🌀 Escape mode (balls / pictures, sounds, particles, texts, export: shared with Merge)
    escape_rings: int = 8              # how many rings to escape (2-30)
    escape_inner_radius: float = 140.0 # px, innermost ring
    escape_outer_radius: float = 480.0 # px, outermost ring
    escape_ring_thickness: float = 12.0
    escape_center_y: float = 0.52      # ring centre, fraction of the height
    escape_gap_deg: float = 56.0       # gap width in degrees
    escape_gap_jitter: float = 12.0    # +/- random degrees per ring
    escape_spin: float = 70.0          # degrees per second (innermost ring)
    escape_spin_step: float = 0.12     # each ring spins this much faster than the one inside it
    escape_alternate: bool = True      # neighbouring rings spin in opposite directions
    escape_ball_radius: float = 34.0
    escape_ball_growth: float = 1.0    # ball size x this per escape (1.08 = grows)
    escape_ball_speed: float = 900.0   # start speed px/s
    escape_min_speed: float = 650.0    # never slower than this
    escape_max_speed: float = 1700.0   # never faster than this
    escape_gravity: float = 1400.0
    escape_bounce: float = 1.0         # elasticity of ball + rings
    escape_assist: bool = True         # a ring nobody escapes for a while slowly opens its gap
    escape_assist_after: float = 3.5   # seconds without an escape before the gap starts opening
    escape_assist_speed: float = 14.0  # degrees per second the gap opens
    escape_trail: int = 10             # trail length in frames (0 = off)
    escape_ring_glow: float = 0.5      # 0..1
    escape_ring_colors: list = field(default_factory=list)   # "" / empty = palette tier colours
    escape_ball_color: str = ""        # plain ball colour ("" = first tier colour)
    escape_evolve: bool = True         # the ball changes to the next tier picture / emoji per escape
    escape_shatter: bool = True        # rings burst into particles when escaped
    escape_counter_text: str = "{escaped}/{rings}"
    escape_counter_size: int = 96
    escape_counter_y: float = 0.165
    escape_final_text: str = "ESCAPED!"
    escape_final_zoom: float = 4.0     # the ball glides to the centre and grows this much at the end (1 = off)
    escape_pitch_low: float = -5.0     # semitones of the first escape
    escape_pitch_high: float = 12.0    # semitones of the last escape
    escape_bounce_pitch: float = -7.0  # bounce sound relative to the current escape pitch
    # 🧱 Breaker mode: balls bounce around an arena and smash a wall of bricks
    breaker_rows: int = 8
    breaker_cols: int = 8
    breaker_pattern: str = "full"      # full | pyramid | diamond | heart | checker | stripes
    breaker_hp: int = 2                # toughest bricks take this many hits (top rows are toughest)
    breaker_balls: int = 1             # balls at the start
    breaker_split_every: int = 6       # +1 ball every N bricks broken (0 = never)
    breaker_max_balls: int = 9
    breaker_ball_radius: float = 22.0
    breaker_speed: float = 1300.0      # ball speed px/s (kept constant)
    breaker_gravity: float = 0.0       # 0 = classic straight bounces
    breaker_arena_top: float = 0.2     # arena, fractions of the height
    breaker_arena_bottom: float = 0.88
    breaker_arena_margin: float = 50.0 # px from the left / right edge
    breaker_brick_height: float = 46.0
    breaker_brick_gap: float = 8.0
    breaker_brick_round: float = 0.3   # brick corner roundness 0..0.5
    breaker_wall_rows_y: float = 0.08  # gap between the arena top and the first brick row (fraction of arena)
    breaker_trail: int = 6
    breaker_counter_text: str = "{left} left"
    breaker_final_text: str = "CLEARED!"
    accumulate_target: int = 100       # balls to reach
    accumulate_every: int = 6          # +1 ball every N wall hits
    accumulate_counter_text: str = "{broken} / {total}"
    accumulate_final_text: str = "{total} BALLS!"
    drawer_target: int = 97            # % of the arena to paint
    drawer_brush: float = 2.4          # brush radius = ball radius x this
    drawer_balls: int = 1
    drawer_picture: str = ""           # picture to reveal ("" = your first Tiers picture, else generated art)
    drawer_ghost: float = 0.35         # brightness of the unpainted preview of the picture (0 = black)
    drawer_counter_text: str = "{pct}%"
    drawer_final_text: str = "PAINTED!"
    tower_floors: int = 14
    tower_hp: int = 4                  # bounces a glass floor takes before it shatters
    tower_balls: int = 2
    tower_ball_interval: float = 1.2   # seconds between the balls joining
    tower_gravity: float = 2200.0
    tower_floor_height: float = 32.0
    tower_counter_text: str = "{left} floors left"
    tower_final_text: str = "TOWER DOWN!"
    battle_fighters: int = 0           # 0 = one fighter per form (Tiers picture)
    plinko_target: int = 100           # points to reach
    plinko_balls: int = 120            # balls available
    plinko_interval: float = 0.35      # seconds between balls
    plinko_rows: int = 9
    plinko_slots: int = 7
    plinko_peg_radius: float = 9.0
    plinko_ball_radius: float = 23.0
    plinko_gravity: float = 1900.0
    plinko_counter_text: str = "{score} / {total}"
    plinko_final_text: str = "JACKPOT!"
    race_racers: int = 6               # pictures racing
    race_rows: int = 14
    race_peg_radius: float = 9.0
    race_ball_radius: float = 30.0
    race_gravity: float = 500.0
    race_counter_text: str = "{time}s"
    race_final_text: str = "WINNER!"
    chain_balls: int = 70              # pictures floating in the arena
    chain_radius: float = 120.0        # blast radius of a pop
    chain_speed: float = 150.0         # drift speed
    chain_ball_radius: float = 24.0
    chain_counter_text: str = "{broken} / {total}"
    chain_final_text: str = "CHAIN COMPLETE!"
    countdown_balls: int = 30          # pictures at the start
    countdown_seconds: float = 20.0    # the countdown: one is out at every tick until one is left
    countdown_speed: float = 170.0
    countdown_ball_radius: float = 28.0
    countdown_counter_text: str = "{left} LEFT"
    countdown_final_text: str = "SURVIVOR!"
    colorsort_balls: int = 40          # pictures to sort
    colorsort_zones: int = 4           # goal rings (2-8, at most the number of forms)
    colorsort_zone_radius: float = 90.0
    colorsort_pull: float = 2.2        # how strongly a picture turns toward its ring (rad/s)
    colorsort_speed: float = 230.0
    colorsort_ball_radius: float = 24.0
    colorsort_counter_text: str = "{left} LEFT"
    colorsort_final_text: str = "SORTED!"
    voting_balls: int = 8              # candidates (pictures)
    voting_seconds: float = 20.0       # total voting time: one is voted out at the end of every round
    voting_speed: float = 150.0
    voting_ball_radius: float = 80.0
    voting_counter_text: str = "{left} LEFT"
    voting_final_text: str = "WINNER!"
    # 🎳 Bowling Strike (v0.23.0): pins in a triangle at the top of the lane, the ball is thrown
    # from the bottom and knocked pins fly; every pin down is a note higher, STRIKE! when all fall
    bowling_pins: int = 10             # pins standing (triangle rows are filled first)
    bowling_rows: int = 4              # rows of the pin triangle (1+2+3+4 = 10)
    bowling_ball_radius: float = 30.0
    bowling_speed: float = 1250.0      # throw speed px/s
    bowling_pin_radius: float = 22.0
    bowling_pin_hp: int = 1            # hits a pin takes (2 = the back rows need two hits)
    bowling_pin_spread: float = 1.0    # spacing multiplier of the triangle
    bowling_max_throws: int = 12       # throws before the run gives up (safety cap)
    bowling_counter_text: str = "{broken} / {total} PINS"
    bowling_final_text: str = "STRIKE!"
    # 🏗️ Tower Stack (v0.23.0): a crane swings a block over the tower and drops it; every block
    # placed is a note higher; enough sloppy drops in a row topple the tower (TOPPLED!)
    stacker_target: int = 10           # blocks to stack
    stacker_block_w: float = 150.0
    stacker_block_h: float = 52.0
    stacker_tolerance: float = 0.62    # |offset| (x block width) that still counts as a clean drop
    stacker_miss_limit: int = 3        # sloppy drops in a row before the tower topples
    stacker_swing: float = 0.55        # crane sway amplitude (x half width)
    stacker_swing_period: float = 3.2  # seconds per sway
    stacker_drop_height: float = 0.10  # spawn height, fraction of the arena
    stacker_interval: float = 0.6      # seconds between blocks
    stacker_counter_text: str = "{broken} HIGH"
    stacker_final_text: str = "TOWER KING!"
    # 🫧 Bubble Pop (v0.23.0): bubbles rise from the bottom, your ball pops them one by one
    bubble_target: int = 30
    bubble_spawn_interval: float = 0.35
    bubble_radius: float = 34.0
    bubble_speed: float = 170.0        # rise speed px/s
    bubble_wobble: float = 26.0        # sideways sway px
    bubble_wobble_speed: float = 2.2
    bubble_ball_radius: float = 26.0
    bubble_ball_speed: float = 700.0
    bubble_counter_text: str = "{broken} / {total}"
    bubble_final_text: str = "ALL POPPED!"
    # ---- 🪐 Orbit 3D (perspective rings, no GPU) ----
    orbit_rings: int = 8                 # how many rings to clear
    orbit_camera_dist: float = 760.0     # world scale of the tunnel (bigger = tighter shot)
    orbit_ball_radius: float = 74.0
    orbit_ball_y: float = 70.0           # vertical offset of the shot (0 = dead centre)
    orbit_speed_deg: float = 105.0       # lap speed (degrees per second)
    orbit_ring_thickness: int = 8
    orbit_fog: float = 0.45              # how much the far rings fade into the background
    orbit_trail: int = 14
    orbit_counter_text: str = "{cleared} / {total} rings"
    orbit_final_text: str = "FINAL FORM 3D!"
    # 🕳️ Hole Eater (v0.23.0): a hungry hole glides around swallowing drifting balls and grows
    hole_balls: int = 40
    hole_radius: float = 46.0
    hole_growth: float = 0.045         # hole grows this much (x its radius) per ball eaten
    hole_speed: float = 230.0
    hole_eat_radius: float = 0.72      # a ball is eaten inside this (x hole radius)
    hole_ball_radius: float = 24.0
    hole_drift: float = 170.0
    hole_flee: float = 0.55            # 0 = balls never flee, 1 = they dodge hard
    hole_counter_text: str = "{broken} / {total}"
    hole_final_text: str = "ALL EATEN!"
    # ♾️ Infinite Zoom Physics Loop (v0.23.0): a meme cutout tumbles down neon stairs in a dark star
    # space while the camera zooms forever; every bounce sounds deeper as the object grows
    zoom_target: int = 20              # stairs to descend
    zoom_growth: float = 1.42          # camera zoom per step (the endless-zoom illusion)
    zoom_step_time: float = 0.8        # seconds for the first step
    zoom_slow: float = 1.04            # every next step takes this much longer (slower + deeper)
    zoom_platform_w: float = 0.60      # platform width, fraction of the screen
    zoom_platform_th: float = 10.0     # platform line thickness at scale 1
    zoom_ball_size: float = 0.085      # ball radius, fraction of the platform width
    zoom_ball_spin: float = 2.6        # tumble turns per second
    zoom_line_color: str = "#35C8FF"   # glowing blue stair lines
    zoom_line_color2: str = "#1B6FA8"  # risers / dimmer lines
    zoom_glow: float = 0.85            # 0..1 neon glow strength
    zoom_stars: int = 240              # stars in the background (0 = off)
    zoom_star_twinkle: float = 0.5     # 0..1 how much the stars twinkle
    zoom_star_layers: int = 3          # parallax depth layers
    zoom_pitch_start: float = 2.0      # semitones of the first bounce
    zoom_pitch_drop: float = 0.85      # semitones deeper per step
    zoom_bounce_pitch: float = -4.0    # hops on a platform, relative to the step pitch
    zoom_shake: float = 1.0            # landing shake multiplier (0 = off)
    zoom_counter_text: str = "STEP {broken}/{total}"
    zoom_final_text: str = "INFINITE!"
    flip_target: int = 14              # gravity flips to reach
    flip_interval: float = 1.5         # seconds between flips
    flip_balls: int = 6
    flip_gravity: float = 1500.0
    flip_ball_radius: float = 40.0
    flip_counter_text: str = "{broken} / {total}"
    flip_final_text: str = "GRAVITY BROKEN!"
    snake_target: int = 30             # food to eat
    snake_speed: float = 650.0
    snake_turn: float = 3.2            # radians / second
    snake_ball_radius: float = 28.0
    snake_food_size: float = 34.0
    snake_gap: float = 1.15            # segment spacing (x radius)
    snake_counter_text: str = "{broken} / {total}"
    snake_final_text: str = "LONGEST SNAKE!"
    weapon_type: str = "mixed"        # sword | spear | mace | mixed (Weapon Battle)
    weapon_length: float = 1.0
    weapon_spin: float = 1.0
    battle_radius: float = 58.0
    battle_hp: float = 100.0
    battle_damage: float = 18.0        # health lost per hit (scaled by the other fighter's power)
    battle_counter_text: str = "{balls} left"
    battle_final_text: str = "{winner} WINS!"
    breaker_pitch_low: float = -5.0    # first brick
    breaker_pitch_high: float = 14.0   # last brick
    # Glass Rush (also uses the escape_* rings / ball / trail / glow settings)
    glass_hp: int = 6                  # hits the innermost glass ring takes
    glass_hp_growth: float = 1.5       # extra hits per ring further out
    glass_spin: float = 25.0           # degrees per second (rings alternate direction)
    glass_cracks: bool = True          # draw crack lines on hit rings
    glass_crack_color: str = "#FFFFFF"
    glass_counter_text: str = "{broken}/{rings}"
    glass_final_text: str = "SHATTERED!"
    ghost_dark: float = 0.82           # how dark the room is (0 = lights on, 1 = pitch black)
    ghost_light: float = 230.0         # radius (px) of the ghost light that follows the ball
    ghost_phase_every: float = 3.0     # seconds between ghost phases of the front ring (0 = never)
    ghost_phase_len: float = 1.3       # how long the ring stays a ghost
    ghost_counter_text: str = "{escaped}/{rings}"
    ghost_final_text: str = "ESCAPED!"
    rhythm_midi: str = ""              # .mid file ("" = built-in Ode to Joy)
    rhythm_base_note: int = 60         # MIDI note that plays your sound unshifted
    rhythm_transpose: int = 0          # semitones
    rhythm_counter_text: str = "{escaped}/{rings}"
    rhythm_final_text: str = "ENCORE!"
    glass_speed_gain: float = 0.04     # ball speeds up by this fraction with every ring broken
    # batch
    random_knobs: list[str] = field(default_factory=lambda: list(DEFAULT_RANDOM_KNOBS))
    batch_sound_keywords: list[str] = field(default_factory=list)  # one picked per video when "sound_keyword" is on
    batch_dedupe: bool = True          # duplicate checker: compare every new video with the folder's videos
    dedupe_threshold: float = 0.9      # 0..1 similarity (perceptual hash of sampled frames) = "too similar"
    dedupe_action: str = "skip"        # skip (delete + re-render with a new seed) | flag (keep, mark in titles.csv)
    # randomness
    seed: int = 1

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "MergeConfig":
        """Build a config from saved / hand-edited data. A value of the wrong type (or a whole file of
        junk) falls back to that setting's default instead of crashing the app on startup."""
        if not isinstance(d, dict):
            d = {}
        base = cls()
        known = {}
        for k, v in d.items():
            if k not in cls.__dataclass_fields__:
                continue
            cur = getattr(base, k)
            try:
                if isinstance(cur, bool):
                    v = v if isinstance(v, bool) else str(v).lower() in ("1", "true", "on", "yes")
                elif isinstance(cur, int):
                    if isinstance(v, bool) or v is None:
                        continue
                    v = int(round(float(v)))
                elif isinstance(cur, float):
                    if isinstance(v, bool) or v is None:
                        continue
                    v = float(v)
                elif isinstance(cur, str):
                    if not isinstance(v, (str, int, float)):
                        continue
                    v = str(v)
                elif isinstance(cur, list):
                    if not isinstance(v, list):
                        continue
            except (TypeError, ValueError, OverflowError):
                continue
            known[k] = v
        # The first Glorp release saved a compact filled-disc look. Old settings files do not have
        # the wedge controls, so migrate their visual fields to the reference composition while
        # preserving the user's song, text and timing choices.
        if known.get("mode") == "glorp" and "glorp_gap_angle_deg" not in d:
            reference_fields = (
                "glorp_rings", "glorp_center_y", "glorp_inner_radius", "glorp_outer_radius",
                "glorp_ring_thickness", "glorp_gap_deg", "glorp_gap_jitter", "glorp_gap_angle_deg",
                "glorp_gap_spread_deg", "glorp_gap_wobble_deg", "glorp_ring_glow",
                "glorp_ring_brightness", "glorp_visualizer", "glorp_gap_wave", "glorp_wave_points",
                "glorp_core_radius", "glorp_counter_size", "glorp_watermark_y",
            )
            known.update({k: getattr(base, k) for k in reference_fields})
        try:
            cfg = cls(**known)
        except TypeError:
            cfg = cls()
        cfg.tiers = max(MIN_TIERS, min(MAX_TIERS, int(cfg.tiers)))
        cfg.sanitize_export()
        try:
            cfg.clamp()
        except (TypeError, ValueError):
            pass
        return cfg

    def sanitize_export(self) -> None:
        """Clamp export settings to supported values (old/hand-edited presets can't break a render)."""
        try:
            self.fps = max(15, min(120, int(self.fps)))
        except (TypeError, ValueError):
            self.fps = 60
        if self.export_resolution not in RESOLUTIONS: self.export_resolution = "1080p"
        if self.export_quality not in QUALITIES: self.export_quality = "high"
        if self.export_codec not in CODECS: self.export_codec = "h264"
        if self.export_encoder not in ENCODERS: self.export_encoder = "auto"
        if self.export_format not in FORMATS: self.export_format = "mp4"
        try:
            self.audio_bitrate = max(64, min(320, int(self.audio_bitrate)))
        except (TypeError, ValueError):
            self.audio_bitrate = 192

    def export_scale(self) -> float:
        return RESOLUTIONS.get(self.export_resolution, (1080, 1920))[0] / self.width

    def save(self, path: str | Path) -> None:
        Path(path).write_text(json.dumps(self.to_dict(), indent=2, ensure_ascii=False), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path) -> "MergeConfig":
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))

    def resolved_tier_images(self) -> list[str]:
        """Images per tier: folder (natural name order) wins over the picked list."""
        if self.tier_image_folder and Path(self.tier_image_folder).is_dir():
            import re
            files = [p for p in Path(self.tier_image_folder).iterdir() if p.suffix.lower() in IMAGE_EXTS]
            key = lambda p: [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]
            return [str(p) for p in sorted(files, key=key)][: self.tiers]
        return list(self.tier_images)

    def tier_value(self, attr: str, t: int) -> str:
        lst = getattr(self, attr)
        return lst[t] if t < len(lst) and lst[t] else ""

    def tier_radius(self, tier: int) -> float:
        """Ball radius per tier. With auto_fit (default) the growth is adjusted so the Final Form always
        fits the container whatever number of forms (3-15) is picked: at most 70% of the container
        radius, and at least 40% so few forms still end big and satisfying. size_curve / ball_scale on top."""
        hard_max = self.container_radius * 0.95          # never bigger than the container
        if self.size_curve == "custom" and tier < len(self.tier_sizes):
            try:
                r = float(self.tier_sizes[tier])
                if r > 0:
                    return min(hard_max, r * self.ball_scale)
            except (TypeError, ValueError):
                pass
        n = max(2, int(self.tiers))
        g = self.growth
        if self.auto_fit:
            cap = self.container_radius * 0.7
            floor = self.container_radius * 0.4
            if self.base_radius * g ** (n - 1) < floor:
                g = (floor / self.base_radius) ** (1 / (n - 1))
            if self.base_radius * g ** (n - 1) > cap:
                g = (cap / self.base_radius) ** (1 / (n - 1))
        t = min(tier, n - 1)
        if self.size_curve == "linear":
            # same first and last size as the exponential curve, evenly spaced in between
            top = self.base_radius * g ** (n - 1)
            r = self.base_radius + (top - self.base_radius) * t / (n - 1)
        else:
            r = self.base_radius * (g ** t)
        return min(hard_max, r * self.ball_scale)

    def tier_label(self, t: int) -> str:
        return self.tier_value("tier_names", t) or self.tier_value("tier_emojis", t) or f"Tier {t + 1}"

    def tier_pitch(self, t: int) -> float:
        """Semitones for a merge into tier t: manual override, else auto pitch_step per tier."""
        if t < len(self.tier_semitones) and self.tier_semitones[t] not in (None, ""):
            try:
                return float(self.tier_semitones[t])
            except (TypeError, ValueError):
                pass
        return t * self.pitch_step

    def clamp(self) -> "MergeConfig":
        """Keep values in a range the engine can handle (presets / GUI / batch can send anything)."""
        self.tiers = max(MIN_TIERS, min(MAX_TIERS, int(self.tiers)))
        if self.mode != "merge" and self.hook == MODE_HOOKS["merge"]:    # the untouched default hook follows the mode
            self.hook = MODE_HOOKS.get(self.mode, self.hook)
        self.fps = max(15, min(120, int(self.fps)))
        self.spawn_interval = max(0.03, float(self.spawn_interval))
        self.ball_scale = max(0.2, min(4.0, float(self.ball_scale)))
        self.slowmo_factor = max(0.05, min(1.0, float(self.slowmo_factor)))
        self.container_radius = max(120, int(self.container_radius))
        self.container_thickness = max(1, int(self.container_thickness))
        self.fill_cap = max(0.2, min(1.2, float(self.fill_cap)))
        self.auto_sound_count = max(1, min(12, int(self.auto_sound_count)))
        if self.mode not in MODES: self.mode = "merge"
        self.glorp_rings = max(24, min(320, int(self.glorp_rings)))
        self.glorp_counter_start = max(1, min(999999, int(self.glorp_counter_start)))
        self.glorp_duration = max(3.0, min(180.0, float(self.glorp_duration)))
        self.glorp_center_y = max(0.30, min(0.76, float(self.glorp_center_y)))
        self.glorp_inner_radius = max(40.0, min(520.0, float(self.glorp_inner_radius)))
        self.glorp_outer_radius = max(self.glorp_inner_radius + 20.0, min(1400.0, float(self.glorp_outer_radius)))
        self.glorp_ring_thickness = max(0.6, min(12.0, float(self.glorp_ring_thickness)))
        self.glorp_gap_deg = max(8.0, min(120.0, float(self.glorp_gap_deg)))
        self.glorp_gap_jitter = max(0.0, min(45.0, float(self.glorp_gap_jitter)))
        self.glorp_gap_angle_deg = max(-180.0, min(180.0, float(self.glorp_gap_angle_deg)))
        self.glorp_gap_spread_deg = max(0.0, min(180.0, float(self.glorp_gap_spread_deg)))
        self.glorp_gap_wobble_deg = max(0.0, min(45.0, float(self.glorp_gap_wobble_deg)))
        self.glorp_spin = max(-180.0, min(180.0, float(self.glorp_spin)))
        self.glorp_spin_step = max(-0.2, min(0.2, float(self.glorp_spin_step)))
        self.glorp_ball_radius = max(5.0, min(60.0, float(self.glorp_ball_radius)))
        self.glorp_ball_speed = max(100.0, min(3000.0, float(self.glorp_ball_speed)))
        self.glorp_gravity = max(0.0, min(6000.0, float(self.glorp_gravity)))
        self.glorp_bounce = max(0.1, min(1.4, float(self.glorp_bounce)))
        self.glorp_ring_glow = max(0.0, min(1.0, float(self.glorp_ring_glow)))
        self.glorp_ring_brightness = max(0.1, min(1.5, float(self.glorp_ring_brightness)))
        self.glorp_visualizer = max(0.0, min(2.0, float(self.glorp_visualizer)))
        self.glorp_gap_wave = max(0.0, min(2.0, float(self.glorp_gap_wave)))
        self.glorp_wave_points = max(8, min(48, int(self.glorp_wave_points)))
        self.glorp_ball_glow = max(0.0, min(2.0, float(self.glorp_ball_glow)))
        self.glorp_trail = max(0, min(60, int(self.glorp_trail)))
        self.glorp_core_radius = max(40.0, min(300.0, float(self.glorp_core_radius)))
        self.glorp_counter_size = max(24, min(300, int(self.glorp_counter_size)))
        self.glorp_watermark_seconds = max(0.0, min(10.0, float(self.glorp_watermark_seconds)))
        self.glorp_watermark_y = max(0.30, min(0.80, float(self.glorp_watermark_y)))
        self.glorp_final_y = max(0.60, min(0.98, float(self.glorp_final_y)))
        self.glorp_particle_amount = max(0.0, min(4.0, float(self.glorp_particle_amount)))
        self.glorp_big_drop_at = max(0.2, min(0.85, float(self.glorp_big_drop_at)))
        self.escape_rings = max(1, min(30, int(self.escape_rings)))
        self.escape_ring_thickness = max(2.0, float(self.escape_ring_thickness))
        self.escape_inner_radius = max(40.0, float(self.escape_inner_radius))
        self.escape_outer_radius = max(self.escape_inner_radius, min(1000.0, float(self.escape_outer_radius)))
        self.escape_min_speed = max(50.0, float(self.escape_min_speed))
        self.escape_max_speed = max(self.escape_min_speed, float(self.escape_max_speed))
        self.breaker_rows = max(1, min(20, int(self.breaker_rows)))
        self.breaker_cols = max(1, min(16, int(self.breaker_cols)))
        self.breaker_hp = max(1, min(5, int(self.breaker_hp)))
        self.breaker_balls = max(1, min(12, int(self.breaker_balls)))
        self.breaker_max_balls = max(self.breaker_balls, min(30, int(self.breaker_max_balls)))
        self.ghost_dark = max(0.0, min(1.0, float(self.ghost_dark)))
        self.ghost_light = max(60.0, min(600.0, float(self.ghost_light)))
        self.ghost_phase_every = max(0.0, min(20.0, float(self.ghost_phase_every)))
        self.ghost_phase_len = max(0.2, min(6.0, float(self.ghost_phase_len)))
        self.rhythm_base_note = max(0, min(127, int(self.rhythm_base_note)))
        self.rhythm_transpose = max(-36, min(36, int(self.rhythm_transpose)))
        self.glass_hp = max(1, min(12, int(self.glass_hp)))
        self.glass_hp_growth = max(0.0, min(4.0, float(self.glass_hp_growth)))
        self.glass_spin = max(0.0, min(360.0, float(self.glass_spin)))
        self.glass_speed_gain = max(0.0, min(0.3, float(self.glass_speed_gain)))
        self.accumulate_target = max(2, min(500, int(self.accumulate_target)))
        self.accumulate_every = max(1, min(40, int(self.accumulate_every)))
        self.tower_floors = max(2, min(40, int(self.tower_floors)))
        self.tower_hp = max(1, min(10, int(self.tower_hp)))
        self.tower_balls = max(1, min(10, int(self.tower_balls)))
        self.tower_ball_interval = max(0.1, min(10.0, float(self.tower_ball_interval)))
        self.tower_gravity = max(400.0, min(6000.0, float(self.tower_gravity)))
        self.tower_floor_height = max(8.0, min(80.0, float(self.tower_floor_height)))
        self.battle_fighters = max(0, min(30, int(self.battle_fighters)))
        if self.battle_fighters == 1: self.battle_fighters = 2
        self.plinko_target = max(5, min(2000, int(self.plinko_target)))
        self.plinko_balls = max(1, min(1000, int(self.plinko_balls)))
        self.plinko_interval = max(0.05, min(5.0, float(self.plinko_interval)))
        self.plinko_rows = max(3, min(16, int(self.plinko_rows)))
        self.plinko_slots = max(3, min(11, int(self.plinko_slots)))
        self.plinko_peg_radius = max(3.0, min(30.0, float(self.plinko_peg_radius)))
        self.plinko_ball_radius = max(8.0, min(40.0, float(self.plinko_ball_radius)))
        self.plinko_gravity = max(400.0, min(5000.0, float(self.plinko_gravity)))
        self.race_racers = max(2, min(12, int(self.race_racers)))
        self.race_rows = max(4, min(18, int(self.race_rows)))
        self.race_peg_radius = max(3.0, min(20.0, float(self.race_peg_radius)))
        self.race_ball_radius = max(10.0, min(46.0, float(self.race_ball_radius)))
        self.race_gravity = max(400.0, min(5000.0, float(self.race_gravity)))
        self.countdown_balls = max(2, min(200, int(self.countdown_balls)))
        self.countdown_seconds = max(3.0, min(120.0, float(self.countdown_seconds)))
        self.countdown_speed = max(60.0, min(1500.0, float(self.countdown_speed)))
        self.countdown_ball_radius = max(8.0, min(70.0, float(self.countdown_ball_radius)))
        self.colorsort_balls = max(2, min(200, int(self.colorsort_balls)))
        self.colorsort_zones = max(2, min(8, int(self.colorsort_zones)))
        self.colorsort_zone_radius = max(40.0, min(160.0, float(self.colorsort_zone_radius)))
        self.colorsort_pull = max(0.3, min(10.0, float(self.colorsort_pull)))
        self.colorsort_speed = max(60.0, min(1500.0, float(self.colorsort_speed)))
        self.colorsort_ball_radius = max(8.0, min(60.0, float(self.colorsort_ball_radius)))
        self.voting_balls = max(2, min(30, int(self.voting_balls)))
        self.voting_seconds = max(4.0, min(120.0, float(self.voting_seconds)))
        self.voting_speed = max(60.0, min(900.0, float(self.voting_speed)))
        self.voting_ball_radius = max(16.0, min(160.0, float(self.voting_ball_radius)))
        self.chain_balls = max(2, min(300, int(self.chain_balls)))
        self.chain_radius = max(60.0, min(500.0, float(self.chain_radius)))
        self.chain_speed = max(60.0, min(1500.0, float(self.chain_speed)))
        self.chain_ball_radius = max(8.0, min(60.0, float(self.chain_ball_radius)))
        self.flip_target = max(2, min(60, int(self.flip_target)))
        self.flip_interval = max(0.6, min(5.0, float(self.flip_interval)))
        self.flip_balls = max(1, min(40, int(self.flip_balls)))
        self.flip_gravity = max(300.0, min(4000.0, float(self.flip_gravity)))
        self.flip_ball_radius = max(10.0, min(60.0, float(self.flip_ball_radius)))
        self.snake_target = max(2, min(120, int(self.snake_target)))
        self.snake_speed = max(200.0, min(1500.0, float(self.snake_speed)))
        self.snake_turn = max(1.0, min(8.0, float(self.snake_turn)))
        self.snake_ball_radius = max(12.0, min(50.0, float(self.snake_ball_radius)))
        self.snake_food_size = max(16.0, min(70.0, float(self.snake_food_size)))
        self.snake_gap = max(0.6, min(2.0, float(self.snake_gap)))
        if self.weapon_type not in WEAPON_TYPES: self.weapon_type = "mixed"
        self.bowling_pins = max(1, min(60, int(self.bowling_pins)))
        self.bowling_rows = max(1, min(8, int(self.bowling_rows)))
        self.bowling_ball_radius = max(10.0, min(60.0, float(self.bowling_ball_radius)))
        self.bowling_speed = max(300.0, min(3000.0, float(self.bowling_speed)))
        self.bowling_pin_radius = max(6.0, min(40.0, float(self.bowling_pin_radius)))
        self.bowling_pin_hp = max(1, min(4, int(self.bowling_pin_hp)))
        self.bowling_pin_spread = max(0.5, min(2.5, float(self.bowling_pin_spread)))
        self.bowling_max_throws = max(1, min(60, int(self.bowling_max_throws)))
        self.stacker_target = max(2, min(60, int(self.stacker_target)))
        self.stacker_block_w = max(50.0, min(300.0, float(self.stacker_block_w)))
        self.stacker_block_h = max(16.0, min(120.0, float(self.stacker_block_h)))
        self.stacker_tolerance = max(0.1, min(1.4, float(self.stacker_tolerance)))
        self.stacker_miss_limit = max(1, min(10, int(self.stacker_miss_limit)))
        self.stacker_swing = max(0.0, min(1.4, float(self.stacker_swing)))
        self.stacker_swing_period = max(0.8, min(12.0, float(self.stacker_swing_period)))
        self.stacker_drop_height = max(0.04, min(0.4, float(self.stacker_drop_height)))
        self.stacker_interval = max(0.2, min(6.0, float(self.stacker_interval)))
        self.bubble_target = max(2, min(400, int(self.bubble_target)))
        self.bubble_spawn_interval = max(0.05, min(5.0, float(self.bubble_spawn_interval)))
        self.bubble_radius = max(10.0, min(80.0, float(self.bubble_radius)))
        self.bubble_speed = max(20.0, min(600.0, float(self.bubble_speed)))
        self.bubble_wobble = max(0.0, min(120.0, float(self.bubble_wobble)))
        self.bubble_wobble_speed = max(0.3, min(10.0, float(self.bubble_wobble_speed)))
        self.bubble_ball_radius = max(8.0, min(60.0, float(self.bubble_ball_radius)))
        self.bubble_ball_speed = max(200.0, min(2500.0, float(self.bubble_ball_speed)))
        self.orbit_rings = max(2, min(40, int(self.orbit_rings)))
        self.orbit_camera_dist = max(260.0, min(2400.0, float(self.orbit_camera_dist)))
        self.orbit_ball_radius = max(8.0, min(90.0, float(self.orbit_ball_radius)))
        self.orbit_ball_y = max(0.0, min(400.0, float(self.orbit_ball_y)))
        self.orbit_speed_deg = max(8.0, min(400.0, float(self.orbit_speed_deg)))
        self.orbit_ring_thickness = max(1, min(14, int(self.orbit_ring_thickness)))
        self.orbit_fog = max(0.0, min(0.9, float(self.orbit_fog)))
        self.orbit_trail = max(0, min(40, int(self.orbit_trail)))
        self.hole_balls = max(2, min(200, int(self.hole_balls)))
        self.hole_radius = max(16.0, min(160.0, float(self.hole_radius)))
        self.hole_growth = max(0.0, min(0.3, float(self.hole_growth)))
        self.hole_speed = max(40.0, min(1200.0, float(self.hole_speed)))
        self.hole_eat_radius = max(0.3, min(1.5, float(self.hole_eat_radius)))
        self.hole_ball_radius = max(8.0, min(60.0, float(self.hole_ball_radius)))
        self.hole_drift = max(40.0, min(1200.0, float(self.hole_drift)))
        self.hole_flee = max(0.0, min(1.0, float(self.hole_flee)))
        self.zoom_target = max(3, min(80, int(self.zoom_target)))
        self.zoom_growth = max(1.05, min(2.2, float(self.zoom_growth)))
        self.zoom_step_time = max(0.25, min(3.0, float(self.zoom_step_time)))
        self.zoom_slow = max(1.0, min(1.3, float(self.zoom_slow)))
        self.zoom_platform_w = max(0.3, min(0.95, float(self.zoom_platform_w)))
        self.zoom_platform_th = max(2.0, min(30.0, float(self.zoom_platform_th)))
        self.zoom_ball_size = max(0.02, min(0.3, float(self.zoom_ball_size)))
        self.zoom_ball_spin = max(0.0, min(12.0, float(self.zoom_ball_spin)))
        self.zoom_glow = max(0.0, min(1.0, float(self.zoom_glow)))
        self.zoom_stars = max(0, min(1200, int(self.zoom_stars)))
        self.zoom_star_twinkle = max(0.0, min(1.0, float(self.zoom_star_twinkle)))
        self.zoom_star_layers = max(1, min(5, int(self.zoom_star_layers)))
        self.zoom_pitch_start = max(-12.0, min(24.0, float(self.zoom_pitch_start)))
        self.zoom_pitch_drop = max(0.0, min(3.0, float(self.zoom_pitch_drop)))
        self.zoom_bounce_pitch = max(-12.0, min(12.0, float(self.zoom_bounce_pitch)))
        self.weapon_length = max(0.5, min(2.0, float(self.weapon_length)))
        self.weapon_spin = max(0.2, min(3.0, float(self.weapon_spin)))
        self.battle_radius = max(10.0, min(120.0, float(self.battle_radius)))
        self.battle_hp = max(10.0, min(1000.0, float(self.battle_hp)))
        self.battle_damage = max(1.0, min(200.0, float(self.battle_damage)))
        self.drawer_target = max(10, min(100, int(self.drawer_target)))
        self.drawer_brush = max(2.0, min(6.0, float(self.drawer_brush)))
        self.drawer_balls = max(1, min(6, int(self.drawer_balls)))
        self.drawer_ghost = max(0.0, min(0.8, float(self.drawer_ghost)))
        if self.breaker_pattern not in BREAKER_PATTERNS: self.breaker_pattern = "full"
        if self.dedupe_action not in ("skip", "flag"): self.dedupe_action = "skip"
        self.dedupe_threshold = max(0.5, min(1.0, float(self.dedupe_threshold)))
        if self.image_fit not in IMAGE_FITS: self.image_fit = "smart"
        if self.cutout_style not in CUTOUT_STYLES: self.cutout_style = "disc"
        self.image_zoom = max(1.0, min(4.0, float(self.image_zoom or 1.0)))
        self.ball_rim = max(0.0, min(0.3, float(self.ball_rim)))
        return self

    def video_seconds(self) -> float:
        """Upper bound of the video length (for progress bars).

        Glorp can follow an uploaded song, so the exact duration is discovered by the simulation;
        use the safe 180 second cap here rather than making the render progress bar finish early.
        """
        if self.mode == "glorp":
            return (180.0 if (self.until_finished or self.glorp_follow_song) else self.glorp_duration) + self.end_hold_seconds
        return (180.0 if self.until_finished else self.max_seconds) + self.end_hold_seconds


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def color_or(h: str, fallback: tuple) -> tuple:
    """Hex colour, or the fallback when empty / invalid."""
    if not h:
        return fallback
    try:
        return hex_to_rgb(h)
    except (ValueError, TypeError):
        return fallback
