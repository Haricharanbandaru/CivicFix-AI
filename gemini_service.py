"""
CivicFix AI - AI Vision Analysis Service
Provides modular AI image analysis with both real Gemini API integration
and an intelligent, demo-safe simulated vision analyzer by default.
"""

import os
import random
import time
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()


def is_gemini_configured():
    """Returns True if a valid Gemini API key is configured in the environment."""
    return bool(GEMINI_API_KEY and len(GEMINI_API_KEY) > 10)


def analyze_image(image_path, user_hint=""):
    """
    Main entry point for analyzing civic defect images.
    If GEMINI_API_KEY is configured, it calls the real Gemini API.
    Otherwise, it defaults to the robust, demo-safe mock AI analyzer.
    """
    if is_gemini_configured():
        try:
            return _call_gemini_api(image_path, user_hint)
        except Exception as e:
            print(f"[Gemini API Error] Falling back to demo analyzer: {e}")
            return _mock_ai_analyzer(image_path, user_hint)
    else:
        return _mock_ai_analyzer(image_path, user_hint)


def _call_gemini_api(image_path, user_hint=""):
    """
    Calls Google Gemini Vision model to inspect the image and return structured JSON.
    Uses google-genai SDK when available.
    """
    try:
        from google import genai
        from google.genai import types
        from PIL import Image

        client = genai.Client(api_key=GEMINI_API_KEY)
        img = Image.open(image_path)

        prompt = """
        You are an AI civic infrastructure auditor for Bangalore city municipal administration (BBMP).
        Analyze this image of a civic defect or public hazard.
        Respond with ONLY valid JSON containing:
        {
          "category": "Road Hazards" | "Water & Drainage" | "Street Lighting" | "Solid Waste Management" | "Pedestrian Infrastructure" | "Traffic & Signage",
          "severity": "Low" | "Medium" | "High" | "Critical",
          "confidence": float between 0.85 and 0.99,
          "title": "Short descriptive title of the hazard",
          "summary": "Detailed technical analysis of the damage, estimated dimensions, and safety risks",
          "department": "Appropriate municipal department (e.g., BBMP Road Infrastructure, BWSSB Water Supply, BESCOM Power, BBMP Solid Waste)",
          "suggested_action": "Immediate corrective action recommended"
        }
        """

        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[prompt, img],
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )

        import json
        data = json.loads(response.text)
        data['engine'] = 'Gemini 2.5 Flash (Live)'
        return data

    except Exception as exc:
        raise RuntimeError(f"Gemini API invocation failed: {exc}")


def _mock_ai_analyzer(image_path, user_hint=""):
    """
    Realistic simulated AI Vision Analyzer for hackathon and offline demonstrations.
    Intelligently inspects filename keywords or returns contextual Bangalore municipal defects.
    """
    # Simulate a brief 400ms computational latency for realistic UI scanner feedback
    time.sleep(0.4)

    filename = os.path.basename(image_path).lower() if image_path else ""
    hint = user_hint.lower()

    # Pre-crafted high-fidelity civic defect scenarios tailored for Bangalore
    scenarios = {
        'pothole': {
            'category': 'Road Hazards',
            'severity': 'High',
            'confidence': 0.94,
            'title': 'Severe Road Surface Crater / Pothole',
            'summary': 'Deep asphalt disintegration (~50cm diameter, 12cm depth) with sharp edge exposure. High danger index for two-wheelers and auto-rickshaws, especially under monsoon waterlogging.',
            'department': 'BBMP Major Roads & Surface Infrastructure',
            'suggested_action': 'Deploy rapid cold/hot mix asphalt patch crew within 24 hours.'
        },
        'water': {
            'category': 'Water & Drainage',
            'severity': 'Critical',
            'confidence': 0.96,
            'title': 'High-Pressure Water Main Rupture / Drainage Overflow',
            'summary': 'Underground municipal pipe leakage causing surface flooding, pavement erosion, and loss of treated drinking water. Potential sinkhole formation risk.',
            'department': 'BWSSB (Bangalore Water Supply & Sewerage Board)',
            'suggested_action': 'Dispatch emergency pipeline isolation valve team immediately.'
        },
        'light': {
            'category': 'Street Lighting',
            'severity': 'Medium',
            'confidence': 0.91,
            'title': 'Non-Functional LED Street Luminaire / Loose Wiring',
            'summary': 'Damaged or dead street luminaire causing black-spot pedestrian corridor at night. Exposed junction wire risk near pole base.',
            'department': 'BESCOM Street Lighting Operations',
            'suggested_action': 'Replace LED driver unit and insulate wiring junction box.'
        },
        'garbage': {
            'category': 'Solid Waste Management',
            'severity': 'Medium',
            'confidence': 0.93,
            'title': 'Illegal Street Corner Garbage Dump / Blocked Footpath',
            'summary': 'Accumulation of unsegregated organic and commercial plastic waste on pedestrian footpath. Creates public health nuisance and vector breeding hazard.',
            'department': 'BBMP Solid Waste Management Division',
            'suggested_action': 'Dispatch compacting compactor truck and install anti-dumping surveillance notice.'
        },
        'footpath': {
            'category': 'Pedestrian Infrastructure',
            'severity': 'High',
            'confidence': 0.89,
            'title': 'Broken Footpath Slab / Open Utility Chamber',
            'summary': 'Missing or broken concrete footpath pavers with an open underground cable trench. Severe trip hazard for elderly pedestrians and visually impaired citizens.',
            'department': 'BBMP Ward Civil Works & Footpath Renewal',
            'suggested_action': 'Install safety barricade and replace reinforced concrete cover slab.'
        },
        'traffic': {
            'category': 'Traffic & Signage',
            'severity': 'High',
            'confidence': 0.92,
            'title': 'Traffic Signal Outage / Damaged Median Blinker',
            'summary': 'Amber/Red transit blinker out of order at busy four-way junction, resulting in chaotic vehicular bottleneck and elevated accident risk.',
            'department': 'Bangalore Traffic Police (BTP) & BBMP Traffic Engineering Cell',
            'suggested_action': 'Power cycle controller unit and replace faulty LED module.'
        }
    }

    # Match based on filename or hint keywords if available
    matched_key = None
    for key in scenarios:
        if key in filename or key in hint:
            matched_key = key
            break

    # If not matched, select one randomly or based on hash of filename
    if not matched_key:
        keys = list(scenarios.keys())
        idx = hash(filename) % len(keys) if filename else random.randint(0, len(keys) - 1)
        matched_key = keys[idx]

    result = dict(scenarios[matched_key])
    # Add slight natural variation to confidence score (e.g. 0.91 to 0.97)
    result['confidence'] = round(0.88 + (random.random() * 0.09), 2)
    result['engine'] = 'CivicFix AI Vision Engine (Simulation Mode)'
    return result
