import os
import json


def load_raw_match(path="data/raw"):
    with open(path, "r", encoding="utf-8") as file:
        match_data = json.load(file)
    return match_data


def parse_match(
    match_data,
    targeted_data=[
        "win",
        "killParticipation",
        "teamPosition",
        "championNamepuuidriotIdGameName",
    ],
):
    resulting_data = []
    for i in targeted_data:
        resulting_data.append(match_data["info"]["participants"])
    return resulting_data
