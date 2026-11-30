"""
CivicFix AI - Database Seed Script
Populates the SQLite database with realistic Bangalore municipal infrastructure issues,
GPS coordinates, statuses, and generated defect preview images for hackathon demonstrations.
"""

import os
from datetime import datetime, timedelta, timezone
from PIL import Image, ImageDraw, ImageFont
import database

UPLOADS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'uploads')
os.makedirs(UPLOADS_DIR, exist_ok=True)


def create_sample_image(filename, title, category, color):
    """Generates a modern, clean placeholder defect image using Pillow."""
    file_path = os.path.join(UPLOADS_DIR, filename)
    if os.path.exists(file_path):
        return filename

    width, height = 640, 400
    img = Image.new('RGB', (width, height), color=(15, 23, 42))  # Dark slate navy
    draw = ImageDraw.Draw(img)

    # Gradient-style subtle frame
    draw.rectangle([10, 10, width - 10, height - 10], outline=(30, 41, 59), width=2)

    # Accent color top banner
    draw.rectangle([20, 20, width - 20, 70], fill=color)

    # Draw basic text
    draw.text((35, 33), f"CIVIC HAZARD: {category.upper()}", fill=(255, 255, 255))
    draw.rectangle([20, 90, width - 20, height - 40], fill=(24, 32, 52))

    # Center label box
    draw.text((40, 120), title, fill=(240, 246, 252))
    draw.text((40, 160), f"Location: Bangalore Metropolitan Area", fill=(148, 163, 184))
    draw.text((40, 190), f"Status: Verified by CivicFix AI Engine", fill=(0, 242, 254))

    # Simulated defect visual badge
    draw.rectangle([40, 230, 240, 330], outline=color, width=3)
    draw.text((55, 270), "[ AI EVIDENCE PHOTO ]", fill=color)

    img.save(file_path, "JPEG", quality=85)
    return filename


SAMPLE_ISSUES = [
    {
        'ticket_id': 'CVX-BLR-1001',
        'title': 'Severe Road Crater & Asphalt Disintegration',
        'category': 'Road Hazards',
        'description': 'Large pothole measuring approx 45cm diameter and 12cm deep right after the 12th Main junction. Two-wheelers frequently swerving into oncoming traffic.',
        'severity': 'High',
        'status': 'In Progress',
        'latitude': 12.9719,
        'longitude': 77.6412,
        'address': '100 Feet Road, near 12th Main Junction, Indiranagar',
        'landmark': 'Opposite Metro Pillar 84',
        'image_filename': 'pothole_indiranagar.jpg',
        'image_meta': ('pothole_indiranagar.jpg', 'Indiranagar 100ft Road Crater', 'Road Hazards', (239, 68, 68)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Road Hazards',
        'ai_confidence': 0.95,
        'ai_summary': 'Deep road surface crater with severe bitumen fatigue. Poses acute rollover threat for two-wheelers during night and monsoon hours.',
        'ai_department': 'BBMP Major Roads Division',
        'citizen_name': 'Rohan Sharma',
        'citizen_contact': 'rohan.blr@example.com',
        'days_ago': 3,
        'logs': [
            ('Submitted', 'Complaint submitted with geolocation and photo by citizen.', 'Citizen Portal', 3),
            ('Under Review', 'Verified by BBMP East Zone field inspector.', 'Insp. M. Gowda', 2),
            ('In Progress', 'Hot-mix asphalt patch team assigned. Work scheduled for tonight 11:00 PM.', 'Roads Dept Dispatcher', 1)
        ]
    },
    {
        'ticket_id': 'CVX-BLR-1002',
        'title': 'High Pressure Water Pipeline Rupture',
        'category': 'Water & Drainage',
        'description': 'Underground BWSSB drinking water pipeline has burst, gushing gallons of clean water across the carriageway and undermining road foundation.',
        'severity': 'Critical',
        'status': 'Under Review',
        'latitude': 12.9352,
        'longitude': 77.6245,
        'address': '80 Feet Road, 4th Block, Koramangala',
        'landmark': 'Near Sony World Signal',
        'image_filename': 'water_koramangala.jpg',
        'image_meta': ('water_koramangala.jpg', 'Koramangala Water Line Rupture', 'Water & Drainage', (14, 165, 233)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Water & Drainage',
        'ai_confidence': 0.98,
        'ai_summary': 'High pressure subterranean main breach causing localized road flooding and erosion of asphalt sub-base. Immediate valve shutoff advised.',
        'ai_department': 'BWSSB South Sub-Division',
        'citizen_name': 'Priya Venkat',
        'citizen_contact': 'priya.v@example.com',
        'days_ago': 1,
        'logs': [
            ('Submitted', 'Urgent complaint registered via mobile report portal.', 'Citizen Portal', 1),
            ('Under Review', 'BWSSB maintenance supervisor notified for emergency isolation valve shutdown.', 'System Auto-Triage', 1)
        ]
    },
    {
        'ticket_id': 'CVX-BLR-1003',
        'title': 'Non-Functional Streetlight Blackspot',
        'category': 'Street Lighting',
        'description': 'Four consecutive LED luminaires are dead on 14th Main, plunging the pedestrian crossing into pitch darkness after 7 PM.',
        'severity': 'Medium',
        'status': 'Submitted',
        'latitude': 12.9116,
        'longitude': 77.6389,
        'address': '14th Main Road, Sector 1, HSR Layout',
        'landmark': 'Beside Agara Lake Park entrance',
        'image_filename': 'light_hsr.jpg',
        'image_meta': ('light_hsr.jpg', 'HSR Sector 1 Streetlight Outage', 'Street Lighting', (245, 158, 11)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Street Lighting',
        'ai_confidence': 0.91,
        'ai_summary': 'Complete luminaire failure across 120m stretch. Dark pedestrian corridor elevates safety vulnerability for night commuters.',
        'ai_department': 'BESCOM Street Lighting Cell',
        'citizen_name': 'Ananya Rao',
        'citizen_contact': 'ananya.rao@example.com',
        'days_ago': 2,
        'logs': [
            ('Submitted', 'Report logged with geo-coordinates.', 'Citizen Portal', 2)
        ]
    },
    {
        'ticket_id': 'CVX-BLR-1004',
        'title': 'Shattered Pedestrian Footpath Slabs',
        'category': 'Pedestrian Infrastructure',
        'description': 'Reinforced concrete pavers broken open over a 2-meter storm drain trench. Elderly pedestrians forced to walk on fast-moving traffic lane.',
        'severity': 'High',
        'status': 'Resolved',
        'latitude': 12.9738,
        'longitude': 77.6119,
        'address': 'Mahatma Gandhi Road, near Trinity Circle',
        'landmark': 'Near Trinity Metro Station Exit B',
        'image_filename': 'footpath_mgroad.jpg',
        'image_meta': ('footpath_mgroad.jpg', 'MG Road Broken Footpath Slab', 'Pedestrian Infrastructure', (16, 185, 129)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Pedestrian Infrastructure',
        'ai_confidence': 0.94,
        'ai_summary': 'Structural failure of pedestrian walking slabs directly exposing 1.5m drop into stormwater channel. Severe injury hazard.',
        'ai_department': 'BBMP Central Zone Footpath Cell',
        'citizen_name': 'Karthik Nair',
        'citizen_contact': 'karthik.nair@example.com',
        'days_ago': 6,
        'logs': [
            ('Submitted', 'Report registered with photo evidence.', 'Citizen Portal', 6),
            ('Under Review', 'Inspected by Ward Engineer.', 'Eng. S. Murthy', 5),
            ('In Progress', 'Prefabricated concrete slabs ordered and delivered to site.', 'BBMP Works', 3),
            ('Resolved', 'All slabs replaced and leveled. Walkway restored for public use.', 'Ward 111 Supervisor', 1)
        ]
    },
    {
        'ticket_id': 'CVX-BLR-1005',
        'title': 'Illegal Commercial Waste Dump & Plastic Hazard',
        'category': 'Solid Waste Management',
        'description': 'Over 2 tons of mixed commercial packaging and organic waste dumped along the service road, spilling onto the main carriageway.',
        'severity': 'Medium',
        'status': 'In Progress',
        'latitude': 12.9863,
        'longitude': 77.7342,
        'address': 'ITPL Main Road, Pattandur Agrahara, Whitefield',
        'landmark': 'Opposite International Tech Park Gate 2',
        'image_filename': 'garbage_whitefield.jpg',
        'image_meta': ('garbage_whitefield.jpg', 'Whitefield ITPL Garbage Accumulation', 'Solid Waste Management', (234, 179, 8)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Solid Waste Management',
        'ai_confidence': 0.93,
        'ai_summary': 'High-volume unauthorized dumping blocking stormwater runoff and creating health sanitation hazard.',
        'ai_department': 'BBMP Solid Waste Management Division',
        'citizen_name': 'Deepak Joshi',
        'citizen_contact': 'deepak.j@example.com',
        'days_ago': 4,
        'logs': [
            ('Submitted', 'Citizen report logged.', 'Citizen Portal', 4),
            ('In Progress', 'Compactor trucks and waste marshals deployed on site.', 'BBMP Mahadevapura Zone', 2)
        ]
    },
    {
        'ticket_id': 'CVX-BLR-1006',
        'title': 'Traffic Signal Outage at Major Ring Road Interchange',
        'category': 'Traffic & Signage',
        'description': 'The 4-way electronic traffic light controller is completely off, causing gridlock and dangerous near-collisions during peak office hours.',
        'severity': 'High',
        'status': 'Under Review',
        'latitude': 12.9569,
        'longitude': 77.7011,
        'address': 'Outer Ring Road, Marathahalli Junction',
        'landmark': 'Under Marathahalli Flyover Bridge',
        'image_filename': 'traffic_marathahalli.jpg',
        'image_meta': ('traffic_marathahalli.jpg', 'Marathahalli Traffic Signal Outage', 'Traffic & Signage', (239, 68, 68)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Traffic & Signage',
        'ai_confidence': 0.92,
        'ai_summary': 'Primary intersection signal down. High risk for cross-traffic collisions at heavy volume corridor.',
        'ai_department': 'Bangalore Traffic Police (BTP) & BBMP TEC',
        'citizen_name': 'Siddharth Rao',
        'citizen_contact': 'siddharth@example.com',
        'days_ago': 1,
        'logs': [
            ('Submitted', 'Complaint filed by citizen.', 'Citizen Portal', 1),
            ('Under Review', 'Traffic control room dispatched patrol warden for manual direction.', 'BTP Dispatch', 1)
        ]
    },
    {
        'ticket_id': 'CVX-BLR-1007',
        'title': 'Open Underground Utility Chamber (Missing Cast Iron Cover)',
        'category': 'Water & Drainage',
        'description': 'Heavy cast iron manhole lid missing on residential road. Local residents placed tree branches inside as a warning indicator.',
        'severity': 'Critical',
        'status': 'Resolved',
        'latitude': 13.0031,
        'longitude': 77.5702,
        'address': '8th Cross Road, Malleshwaram West',
        'landmark': 'Near Malleshwaram Railway Station Road',
        'image_filename': 'manhole_malleshwaram.jpg',
        'image_meta': ('manhole_malleshwaram.jpg', 'Malleshwaram Open Utility Chamber', 'Water & Drainage', (16, 185, 129)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Water & Drainage',
        'ai_confidence': 0.97,
        'ai_summary': 'Direct open shaft 2.2 meters deep. Poses extreme threat to pedestrians, two-wheelers, and street animals.',
        'ai_department': 'BWSSB Stormwater Maintenance',
        'citizen_name': 'Geetha Raman',
        'citizen_contact': 'geetha.r@example.com',
        'days_ago': 7,
        'logs': [
            ('Submitted', 'High priority alert logged.', 'Citizen Portal', 7),
            ('Under Review', 'Emergency barricading placed within 3 hours.', 'West Zone Duty Officer', 7),
            ('In Progress', 'High-density cast iron replacement cover dispatched.', 'Stores Depo', 6),
            ('Resolved', 'New heavy-duty locking frame and cover installed and cemented.', 'BWSSB Engineer', 5)
        ]
    },
    {
        'ticket_id': 'CVX-BLR-1008',
        'title': 'Damaged Central Median Guardrail',
        'category': 'Road Hazards',
        'description': 'Bent steel crash barrier protruding 1 meter into fast traffic lane following an overnight collision.',
        'severity': 'Medium',
        'status': 'Submitted',
        'latitude': 12.9308,
        'longitude': 77.5838,
        'address': '33rd Cross, 4th Block, Jayanagar',
        'landmark': 'Near Jayanagar Shopping Complex',
        'image_filename': 'guardrail_jayanagar.jpg',
        'image_meta': ('guardrail_jayanagar.jpg', 'Jayanagar Median Guardrail Hazard', 'Road Hazards', (245, 158, 11)),
        'ai_analyzed': 1,
        'ai_detected_category': 'Road Hazards',
        'ai_confidence': 0.90,
        'ai_summary': 'Damaged galvanized steel W-beam median barrier. Sharp metal projection encroaching active lane.',
        'ai_department': 'BBMP South Infrastructure Cell',
        'citizen_name': 'Vikram Deshmukh',
        'citizen_contact': 'vikram.d@example.com',
        'days_ago': 2,
        'logs': [
            ('Submitted', 'Complaint registered with photo evidence.', 'Citizen Portal', 2)
        ]
    }
]


def seed_database(reset=False):
    """Initializes tables and seeds test records with realistic Bangalore data."""
    database.init_db()
    conn = database.get_db()
    cursor = conn.cursor()

    if reset:
        cursor.execute("DELETE FROM activity_log")
        cursor.execute("DELETE FROM issues")
        conn.commit()

    # Check if data already exists
    cursor.execute("SELECT COUNT(*) as count FROM issues")
    count = cursor.fetchone()['count']
    if count > 0 and not reset:
        print(f"Database already contains {count} issues. Skipping seed.")
        conn.close()
        return

    print("Generating demo images and inserting Bangalore civic issues...")

    now = datetime.now(timezone.utc)

    for item in SAMPLE_ISSUES:
        # Generate sample image
        meta = item['image_meta']
        create_sample_image(meta[0], meta[1], meta[2], meta[3])

        created_time = (now - timedelta(days=item['days_ago'])).strftime('%Y-%m-%d %H:%M:%S')

        cursor.execute("""
            INSERT INTO issues (
                ticket_id, title, category, description, severity, status,
                latitude, longitude, address, landmark, image_filename,
                ai_analyzed, ai_detected_category, ai_confidence, ai_summary, ai_department,
                citizen_name, citizen_contact, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item['ticket_id'],
            item['title'],
            item['category'],
            item['description'],
            item['severity'],
            item['status'],
            item['latitude'],
            item['longitude'],
            item['address'],
            item['landmark'],
            item['image_filename'],
            item['ai_analyzed'],
            item['ai_detected_category'],
            item['ai_confidence'],
            item['ai_summary'],
            item['ai_department'],
            item['citizen_name'],
            item['citizen_contact'],
            created_time,
            now.strftime('%Y-%m-%d %H:%M:%S')
        ))

        issue_id = cursor.lastrowid

        # Insert activity logs for this issue
        for log_status, log_notes, log_by, log_days_ago in item['logs']:
            log_time = (now - timedelta(days=log_days_ago)).strftime('%Y-%m-%d %H:%M:%S')
            cursor.execute("""
                INSERT INTO activity_log (issue_id, status, notes, updated_by, timestamp)
                VALUES (?, ?, ?, ?, ?)
            """, (issue_id, log_status, log_notes, log_by, log_time))

    conn.commit()
    conn.close()
    print("Database seeding completed successfully with 8 Bangalore civic records.")


if __name__ == '__main__':
    seed_database(reset=True)
