# Error Analysis

Two held-out screen-related phrases were misrouted to knock. An unsupported AC command proposed sleep. Added explicit knock and rest evidence gates. Raw weights unchanged. Many valid phrases still abstain. Rejecting unknown actions matters more than maximizing coverage.

[
  {
    "t": "एक डांस हो जाए",
    "k": "DANCE",
    "y": "DANCE",
    "got": "UNKNOWN",
    "reason": "PARAMETERS"
  },
  {
    "t": "दो कदम चलो",
    "k": "WALK",
    "y": "WALK",
    "got": "UNKNOWN",
    "reason": "PARAMETERS"
  },
  {
    "t": "zara tehel lo",
    "k": "WALK",
    "y": "UNKNOWN",
    "got": "UNKNOWN",
    "reason": "OUT_OF_DOMAIN"
  },
  {
    "t": "screen पर टहलो",
    "k": "WALK",
    "y": "KNOCK",
    "got": "KNOCK",
    "reason": "PROPOSAL_ONLY"
  },
  {
    "t": "thodi neend le",
    "k": "SLEEP",
    "y": "UNKNOWN",
    "got": "UNKNOWN",
    "reason": "OUT_OF_DOMAIN"
  },
  {
    "t": "jaag jao yaar",
    "k": "WAKE",
    "y": "WAKE",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "अब wake up",
    "k": "WAKE",
    "y": "SLEEP",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "meow karke dikha",
    "k": "MEOW",
    "y": "MEOW",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "एक बार meow",
    "k": "MEOW",
    "y": "MEOW",
    "got": "UNKNOWN",
    "reason": "PARAMETERS"
  },
  {
    "t": "नजरों से हट जाओ",
    "k": "HIDE",
    "y": "HIDE",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "chhip jao ab",
    "k": "HIDE",
    "y": "HIDE",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "screen से हटो",
    "k": "HIDE",
    "y": "KNOCK",
    "got": "KNOCK",
    "reason": "PROPOSAL_ONLY"
  },
  {
    "t": "laut ke aao",
    "k": "SHOW",
    "y": "SHOW",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "जरा आवाज और कम कर देना",
    "k": "VOLUME_DOWN",
    "y": "MEOW",
    "got": "UNKNOWN",
    "reason": "INCOMPLETE_PLAN"
  },
  {
    "t": "awaaz neeche karo",
    "k": "VOLUME_DOWN",
    "y": "VOLUME_UP",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "volume थोड़ा घटा दो",
    "k": "VOLUME_DOWN",
    "y": "VOLUME_DOWN",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "जरा जोर से सुनाओ",
    "k": "VOLUME_UP",
    "y": "UNKNOWN",
    "got": "UNKNOWN",
    "reason": "OUT_OF_DOMAIN"
  },
  {
    "t": "awaz unchi karo",
    "k": "VOLUME_UP",
    "y": "VOLUME_UP",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "फोन की टॉर्च जला देना",
    "k": "TORCH_ON",
    "y": "TORCH_ON",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "torch on kar de",
    "k": "TORCH_ON",
    "y": "TORCH_ON",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "torch off kar de",
    "k": "TORCH_OFF",
    "y": "UNKNOWN",
    "got": "UNKNOWN",
    "reason": "OUT_OF_DOMAIN"
  },
  {
    "t": "flashlight बंद कर दो",
    "k": "TORCH_OFF",
    "y": "TORCH_ON",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "चलता हुआ गाना रोक देना",
    "k": "PAUSE",
    "y": "PAUSE",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "music रोकना",
    "k": "PAUSE",
    "y": "PAUSE",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "कोई बढ़िया सा गाना बजा दो",
    "k": "PLAY",
    "y": "UNKNOWN",
    "got": "UNKNOWN",
    "reason": "OUT_OF_DOMAIN"
  },
  {
    "t": "gaane chala de",
    "k": "PLAY",
    "y": "SLEEP",
    "got": "UNKNOWN",
    "reason": "LOW_MARGIN"
  },
  {
    "t": "music चला देना",
    "k": "PLAY",
    "y": "PLAY",
    "got": "UNKNOWN",
    "reason": "DIRECTION"
  },
  {
    "t": "kaisa hai tu",
    "k": "SOCIAL",
    "y": "UNKNOWN",
    "got": "UNKNOWN",
    "reason": "OUT_OF_DOMAIN"
  },
  {
    "group": "unsupported",
    "t": "एसी चालू करो",
    "r": {
      "schema": 1,
      "version": "0.1-E02",
      "type": "ACTION_PLAN",
      "reason": "PROPOSAL_ONLY",
      "actions": [
        {
          "id": "SLEEP",
          "args": {},
          "evidence": {
            "margin": 3.6345,
            "coverage": 0.7667
          }
        }
      ],
      "execute": false
    }
  }
]
