#!/usr/bin/env python3
"""Write the batch-2 A.R.T storyboards from the owner's briefs.

Captions, facts, titles, descriptions, hashtags and pinned comments are copied
from art-batch-2-briefs.md word for word. Nothing is invented here.

  python scripts/shorts/batch2_storyboards.py
"""
from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

LOGO = {"path": "assets/art/art_logo.png", "md5": "9157dd6bc087338235ebafd1d4d4454b",
        "corner": "top-right", "diameter_px": 140, "opacity": 0.72}

CAPTION_STYLE = {"center_y_frac": 0.375, "font_px": 60, "stroke_px": 6,
                 "max_width_px": 900, "background_box": False}

# slug -> everything the schema needs. shots = [(keyframe, motion, caption_index, center?), ...]
VIDEOS = {
    "art-pamukkale": dict(
        topic="Pamukkale", filename="Pamukkale.mp4", schedule="Monday Dec 8, 5:45 PM ET",
        title="Pamukkale: White Terraces That Look Like Snow #shorts",
        captions=["PAMUKKALE, TURKEY", "The cotton castle",
                  "It looks like snow, it is warm mineral stone",
                  "People bathed here 2,000 years ago"],
        facts=["Pamukkale means cotton castle in Turkish. Its white travertine terraces were built by "
               "mineral rich thermal water, and the ancient spa city of Hierapolis sits on top. "
               "It is a UNESCO World Heritage site."],
        description="Pamukkale in Turkey looks like a mountain of snow, but it is warm white stone. These "
                    "travertine terraces were formed by mineral rich thermal springs, and Romans bathed in "
                    "them 2,000 years ago in the city of Hierapolis above. Would you walk barefoot on them? "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#Pamukkale", "#Turkey", "#CottonCastle", "#UnrealPlaces",
                  "#TravelShorts", "#UNESCO", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Be honest, at first look did you think this was snow? ❄️ YES or NO, and your country 💬",
        hook="Be honest, at first look did you think this was snow?",
        prompts={
            "k1": "Brilliant white travertine terraces cascading down the hillside, turquoise mineral pools.",
            "k2": "Aerial of the full white cliff of terraces stepping down the mountain, valley below.",
            "k3": "Close-up of a white scalloped mineral pool rim with warm turquoise water.",
            "k4": "Ancient stone ruins of Hierapolis above the white plateau, columns and theatre.",
            "k5": "Golden hour on the terraces, white rock glowing warm, a few distant visitors.",
        },
        shots=[("k1", "push_in", 0), ("k2", "pan_right", 0), ("k3", "rise", 1),
               ("k1", "pan_left", 1), ("k4", "sink", 2), ("k2", "push_in", 2),
               ("k5", "pan_right", 3), ("k1", "pull_out", 3)],
    ),
    "art-door-to-hell": dict(
        topic="Door to Hell, Turkmenistan", filename="Door to Hell.mp4",
        schedule="Monday Dec 8, 8:45 PM ET",
        title="Door to Hell: The Crater Burning Since 1971 #shorts",
        captions=["DOOR TO HELL, TURKMENISTAN", "A crater of fire in the desert",
                  "It has burned since 1971", "It was never supposed to stay lit"],
        facts=["The Darvaza gas crater in Turkmenistan's Karakum Desert collapsed during drilling in 1971 "
               "and was set on fire to burn off the gas. It has been burning ever since."],
        description="The Door to Hell in Turkmenistan is a natural gas crater that has been on fire since 1971. "
                    "When the ground collapsed during drilling in the Karakum Desert, the crater was lit to burn "
                    "off the gas, and the fire never went out. Would you stand at its edge at night? "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#DoorToHell", "#Turkmenistan", "#Darvaza", "#UnrealPlaces",
                  "#TravelShorts", "#WorldRecords", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Would you stand next to it at night? 🔥 YES or NO, and your country 💬",
        hook="Would you stand next to it at night?",
        prompts={
            "k1": "Night view of the whole crater full of roaring orange flames, dark desert rim.",
            "k2": "Wide dusk shot of the glowing fire crater alone in the flat Karakum Desert.",
            "k3": "Low angle at the crater rim, flames and embers filling the frame, glowing gas jets.",
            "k4": "Aerial at night looking down into the burning crater, ring of fire, desert around.",
            "k5": "Long exposure of the crater under a starry night sky, orange glow on the sand.",
        },
        shots=[("k1", "push_in", 0), ("k4", "rise", 0), ("k2", "pan_right", 1),
               ("k3", "push_in", 1), ("k4", "sink", 2), ("k1", "pan_left", 2),
               ("k5", "pull_out", 3), ("k1", "pull_out", 3)],
    ),
    "art-lake-hillier": dict(
        topic="Lake Hillier", filename="Lake Hillier.mp4", schedule="Tuesday Dec 9, 2:45 PM ET",
        title="Lake Hillier: The Pink Lake That Looks Fake #shorts",
        captions=["LAKE HILLIER, AUSTRALIA", "A bubblegum pink lake",
                  "The color comes from algae in the water", "Blue ocean is right next to it"],
        facts=["Lake Hillier on Middle Island, Western Australia, is famous for its bubblegum pink water, "
               "colored by algae and salt loving bacteria. A thin strip of sand and forest separates it "
               "from the deep blue ocean."],
        description="Lake Hillier in Australia is a pink lake that looks Photoshopped, but the color is natural. "
                    "Algae and salt loving bacteria turn the water bubblegum pink, while the ocean right beside "
                    "it stays deep blue. Real or fake, what did you think at first look? "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#LakeHillier", "#PinkLake", "#Australia", "#UnrealPlaces",
                  "#TravelShorts", "#Nature", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Pink water, honest answer, real or fake? 💗 Tell me and your country 💬",
        hook="Pink water, honest answer, real or fake?",
        prompts={
            "k1": "Aerial of the whole bubblegum pink lake ringed by green forest and white sand.",
            "k2": "Pink lake water and the deep blue ocean divided by a thin strip of sand and trees.",
            "k3": "Close-up of the bright pink water surface with gentle ripples and a pale sand edge.",
            "k4": "High aerial showing the pink lake, the narrow sandbar and the turquoise and blue sea.",
            "k5": "Low drone shot skimming the pink water toward the white beach and blue ocean.",
        },
        shots=[("k1", "push_in", 0), ("k4", "pan_right", 0), ("k3", "rise", 1),
               ("k1", "pan_left", 1), ("k2", "push_in", 2), ("k4", "sink", 2),
               ("k5", "pan_right", 3), ("k1", "pull_out", 3)],
    ),
    "art-fly-geyser": dict(
        topic="Fly Geyser", filename="Fly Geyser.mp4", schedule="Tuesday Dec 9, 5:45 PM ET",
        title="Fly Geyser: The Rainbow Geyser Nobody Planned #shorts",
        captions=["FLY GEYSER, NEVADA", "This geyser was an accident",
                  "A drill hit boiling water in 1964", "The colors are living algae"],
        facts=["Fly Geyser in Nevada is not natural. A 1964 drilling accident released geothermal water, and "
               "mineral cones grew around the leak. Its rainbow colors come from heat loving algae, and it "
               "sits on private ranch land."],
        description="Fly Geyser in Nevada is a rainbow geyser that exists by accident. Drilling in 1964 hit "
                    "geothermal water, minerals built the cones, and heat loving algae painted them red, green "
                    "and gold. Nobody designed it, and it keeps growing today. "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#FlyGeyser", "#Nevada", "#USA", "#UnrealPlaces",
                  "#TravelShorts", "#Nature", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Better than a natural geyser, or not even close? 🌈 Tell me and your country 💬",
        hook="Better than a natural geyser, or not even close?",
        prompts={
            "k1": "The full rainbow geyser: stacked red, green and gold mineral cones spraying water.",
            "k2": "Close-up of the terraced mineral cones, vivid green and rust red algae crusts.",
            "k3": "Water streaming and splashing off the geyser cones into shallow pools below.",
            "k4": "Wide shot of the geyser on flat Nevada ranch land, desert scrub and blue sky.",
            "k5": "Steam rising off the warm pools around the geyser in early morning light.",
        },
        shots=[("k1", "push_in", 0), ("k4", "pan_right", 0), ("k2", "rise", 1),
               ("k3", "sink", 1), ("k1", "pan_left", 2), ("k2", "push_in", 2),
               ("k5", "pan_right", 3), ("k1", "pull_out", 3)],
    ),
    "art-waitomo": dict(
        topic="Waitomo Caves, New Zealand", filename="Waitomo Caves.mp4",
        schedule="Tuesday Dec 9, 8:45 PM ET",
        title="Waitomo Caves: A Cave With Living Stars #shorts",
        captions=["WAITOMO CAVES, NEW ZEALAND", "A cave ceiling full of stars",
                  "The stars are living glowworms", "They exist only in New Zealand"],
        facts=["In the Waitomo Caves of New Zealand, thousands of glowworms called Arachnocampa luminosa light "
               "the cave ceiling like a night sky. This species is found only in New Zealand, and visitors "
               "drift under them by boat in silence."],
        description="The Waitomo Glowworm Caves in New Zealand look like an underground night sky. Thousands of "
                    "living glowworms, a species found only in New Zealand, glow from the cave ceiling while a "
                    "boat drifts beneath them on an underground river. Would you ride in the dark? "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#Waitomo", "#GlowwormCaves", "#NewZealand", "#UnrealPlaces",
                  "#TravelShorts", "#Nature", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Would you ride a boat under them in total darkness? ✨ YES or NO, and your country 💬",
        hook="Would you ride a boat under them in total darkness?",
        prompts={
            "k1": "The glowworm grotto ceiling, thousands of blue-green points of light over dark water.",
            "k2": "A small boat with silhouetted visitors drifting under the glowing cave ceiling.",
            "k3": "Macro of glowworms on the cave roof with their hanging glowing silk threads.",
            "k4": "The underground river and limestone passage lit only by glowworms, reflection below.",
            "k5": "Cave entrance opening onto green New Zealand forest, dark chamber inside.",
        },
        shots=[("k1", "push_in", 0), ("k4", "pan_right", 0), ("k2", "rise", 1),
               ("k3", "sink", 1), ("k1", "pan_left", 2), ("k4", "push_in", 2),
               ("k5", "pan_right", 3), ("k1", "pull_out", 3)],
    ),
    "art-plitvice": dict(
        topic="Plitvice Lakes", filename="Plitvice Lakes.mp4", schedule="Wednesday Dec 10, 2:45 PM ET",
        title="Plitvice Lakes: Waterfalls That Look Photoshopped #shorts",
        captions=["PLITVICE LAKES, CROATIA", "16 lakes stacked like stairs",
                  "About 90 waterfalls connect them", "The water changes color by the hour"],
        facts=["Plitvice Lakes in Croatia links 16 terraced lakes with about 90 waterfalls. Minerals and light "
               "shift the water between turquoise, green and blue, and the whole park is a UNESCO World "
               "Heritage site."],
        description="Plitvice Lakes in Croatia looks like a fantasy movie set, but it is a real national park. "
                    "Sixteen lakes step down through the forest, connected by about 90 waterfalls, and the water "
                    "changes color with the light and minerals. Would this be your first stop in Croatia? "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#Plitvice", "#Croatia", "#Waterfalls", "#UnrealPlaces",
                  "#TravelShorts", "#UNESCO", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Most beautiful park in Europe, yes or no? 💦 Vote and tell me your country 💬",
        hook="Most beautiful park in Europe, yes or no?",
        prompts={
            "k1": "Aerial of the terraced turquoise lakes stepping down through dense green forest.",
            "k2": "A wide curtain of waterfalls pouring over mossy travertine ledges into a turquoise pool.",
            "k3": "Boardwalk path over clear shallow water, forest and falls all around.",
            "k4": "Close-up of water sheeting over green moss-covered limestone barriers.",
            "k5": "Deep turquoise lake surface reflecting forest, seen from the shoreline.",
        },
        shots=[("k1", "push_in", 0), ("k5", "pan_right", 0), ("k2", "rise", 1),
               ("k1", "pan_left", 1), ("k3", "sink", 2), ("k4", "push_in", 2),
               ("k2", "pan_right", 3), ("k1", "pull_out", 3)],
    ),
    "art-rainbow-mountains": dict(
        topic="Zhangye Danxia (Rainbow Mountains)", filename="Rainbow Mountains.mp4",
        schedule="Wednesday Dec 10, 5:45 PM ET",
        title="Rainbow Mountains: Does This Place Look Fake? #shorts",
        captions=["ZHANGYE DANXIA, CHINA", "Rainbow mountains",
                  "The stripes are real rock layers", "24 million years in the making"],
        facts=["The Zhangye Danxia landform in Gansu, China, gets its rainbow stripes from red sandstone and "
               "mineral layers pressed together over about 24 million years. It is a UNESCO World Heritage "
               "site."],
        description="The Rainbow Mountains of Zhangye Danxia in China look painted, but every stripe is real "
                    "rock. Layers of red sandstone and minerals were pressed and lifted over about 24 million "
                    "years to make these rainbow ridges. Real or fake, what did you think at first look? "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#ZhangyeDanxia", "#RainbowMountains", "#China", "#UnrealPlaces",
                  "#TravelShorts", "#UNESCO", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Honest first reaction, painted or real? 🌈 Tell me and your country 💬",
        hook="Honest first reaction, painted or real?",
        prompts={
            "k1": "The striped rainbow ridges of Zhangye Danxia in morning sun, reds, oranges and greys.",
            "k2": "Close view of the sharply banded rock layers curving across a bare hillside.",
            "k3": "Wide panorama of many rainbow ridges and valleys under a clear sky.",
            "k4": "A boardwalk viewpoint above the striped mountains, scale of the ridges below.",
            "k5": "Low sun raking across the ridges, long shadows emphasising the coloured bands.",
        },
        shots=[("k1", "push_in", 0), ("k3", "pan_right", 0), ("k2", "rise", 1),
               ("k1", "pan_left", 1), ("k5", "sink", 2), ("k3", "push_in", 2),
               ("k4", "pan_right", 3), ("k1", "pull_out", 3)],
    ),
    "art-thors-well": dict(
        topic="Thor's Well", filename="Thors Well.mp4", schedule="Wednesday Dec 10, 8:45 PM ET",
        title="Thor's Well: The Ocean Drain That Swallows Waves #shorts",
        captions=["THOR'S WELL, OREGON", "The ocean is draining away",
                  "It is a collapsed sea cave", "High tide makes it explode upward"],
        facts=["Thor's Well at Cape Perpetua, Oregon, is a collapsed sea cave. At high tide, waves surge up "
               "through it and drain back down, making it look like the ocean is emptying into a bottomless "
               "hole."],
        description="Thor's Well in Oregon looks like a drain hole swallowing the Pacific Ocean. It is really a "
                    "collapsed sea cave at Cape Perpetua, and at high tide the surf explodes up through it "
                    "before draining back down. Would you stand close to it? "
                    "Follow Amazing Random Things for more unreal places on Earth.",
        hashtags=["#AmazingRandomThings", "#ThorsWell", "#Oregon", "#USA", "#UnrealPlaces",
                  "#TravelShorts", "#Ocean", "#HiddenPlaces", "#ExploreEarth"],
        pinned="Would you stand close, or watch from far away? 🌊 Tell me and your country 💬",
        hook="Would you stand close, or watch from far away?",
        prompts={
            "k1": "Thor's Well at high tide, sea water bursting up out of the rock hole, spray everywhere.",
            "k2": "Wide shot of the basalt shelf at Cape Perpetua with the well and the surging Pacific behind.",
            "k3": "Looking down into the dark water-filled hole ringed by wet black basalt.",
            "k4": "Water sheeting back down into the well after a surge, froth ringed around the rim.",
            "k5": "Big wave breaking over the basalt shelf at sunset, spray lit orange.",
        },
        shots=[("k1", "push_in", 0), ("k2", "pan_right", 0), ("k3", "rise", 1),
               ("k4", "sink", 1), ("k1", "pan_left", 2), ("k5", "push_in", 2),
               ("k2", "pan_right", 3), ("k1", "pull_out", 3)],
    ),
}


def build(slug: str, v: dict) -> Path:
    kf = {k: {"path": f"projects/{slug}/keyframes/{k}.png", "prompt": p} for k, p in v["prompts"].items()}
    segs = []
    for shot in v["shots"]:
        img, motion, cap = shot[0], shot[1], shot[2]
        s = {"image": img, "motion": motion, "caption": cap}
        segs.append(s)
    sb = {
        "slug": slug,
        "topic": v["topic"],
        "output_filename": v["filename"],
        "channel": "Amazing Random Things",
        "format": "YouTube Short",
        "schedule": v["schedule"],
        "width": 1080, "height": 1920, "fps": 30,
        "duration_min_s": 20, "duration_max_s": 25,
        "voiceover": False,
        "music": {
            "path": f"projects/{slug}/audio/music.wav",
            "beats_per_cut": 5,
            "license_note": "Envato track licensed to the 'Amazing Random Things' Envato project "
                            "(claim-clear, confirmed by the owner). Internal note only, never published.",
        },
        "captions": v["captions"],
        "caption_style": dict(CAPTION_STYLE),
        "logo": dict(LOGO),
        "facts": v["facts"],
        "fact_sources": ["Brief (channel owner, art-batch-2, vidIQ checked Dec 5 2026)"],
        "keyframes": kf,
        "segments": segs,
        "crossfade_s": 0.6,
        "seo": {
            "title": v["title"],
            "description": v["description"],
            "hashtags": v["hashtags"],
            "pinned_comment": v["pinned"],
        },
        "end_card": {"hook": v["hook"], "cta": "Comment below", "seconds": 3.0},
    }
    d = REPO / "projects" / slug
    d.mkdir(parents=True, exist_ok=True)
    p = d / "storyboard.json"
    p.write_text(json.dumps(sb, indent=2, ensure_ascii=False) + "\n")
    return p


if __name__ == "__main__":
    for slug, v in VIDEOS.items():
        print("wrote", build(slug, v))
