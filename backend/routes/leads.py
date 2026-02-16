from flask import request
from flask import Blueprint, jsonify
from db import get_connection

leads_bp = Blueprint("leads", __name__)

# -------------------------------------------------
# GET ALL LEADS (ADMIN TABLE)
# Uses leads.id AS lead_id (alias for frontend)
# -------------------------------------------------


@leads_bp.route("/leads", methods=["GET"])
def get_all_leads():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            l.id AS lead_id,
            l.name,

            MAX(CASE WHEN la.question_key = 'business_sector' THEN la.answer END) AS business_sector,
            MAX(CASE WHEN la.question_key = 'company_size' THEN la.answer END) AS company_size,
            MAX(CASE WHEN la.question_key = 'urgency' THEN la.answer END) AS urgency,

            l.lead_status,
            l.created_at
        FROM leads l
        LEFT JOIN lead_answers la ON la.lead_id = l.id
        GROUP BY l.id
        ORDER BY l.created_at DESC
    """)

    leads = cursor.fetchall()
    conn.close()

    return jsonify(leads)


# -------------------------------------------------
# GET SINGLE LEAD + ANSWERS
# Frontend sends lead_id → mapped to leads.id
# -------------------------------------------------
@leads_bp.route("/leads/<int:lead_id>", methods=["GET"])
def get_lead_detail(lead_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Lead core info
    cursor.execute("SELECT * FROM leads WHERE id = %s", (lead_id,))
    lead = cursor.fetchone()

    if not lead:
        conn.close()
        return jsonify({"error": "Lead not found"}), 404

    # Answers
    cursor.execute("""
        SELECT question_key, answer, created_at
        FROM lead_answers
        WHERE lead_id = %s
        ORDER BY created_at ASC
    """, (lead_id,))
    answers = cursor.fetchall()

    conn.close()

    # Map answers to object
    for a in answers:
        lead[a["question_key"]] = a["answer"]

    lead["lead_id"] = lead["id"]
    lead["answers"] = answers

    return jsonify(lead)


# -----------------------------------------
# UPDATE LEAD STATUS (ADMIN OVERRIDE)
# -----------------------------------------


@leads_bp.route("/leads/<int:lead_id>/status", methods=["PUT"])
def update_lead_status(lead_id):
    data = request.json
    new_status = data.get("lead_status")

    if new_status not in ["HOT", "WARM", "COLD"]:
        return jsonify({"error": "Invalid status"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE leads
        SET lead_status = %s
        WHERE id = %s
    """, (new_status, lead_id))

    conn.commit()
    conn.close()

    return jsonify({
        "status": "updated",
        "lead_id": lead_id,
        "lead_status": new_status
    })

# -----------------------------------------
# AUTO MARK LEAD AS CONTACTED
# -----------------------------------------


@leads_bp.route("/leads/<int:lead_id>/contacted", methods=["PUT"])
def mark_lead_contacted(lead_id):
    conn = get_connection()
    cursor = conn.cursor()

    # If lead is COLD, move it to WARM
    cursor.execute("""
        UPDATE leads
        SET lead_status = 
            CASE 
                WHEN lead_status = 'COLD' THEN 'WARM'
                ELSE lead_status
            END
        WHERE id = %s
    """, (lead_id,))

    conn.commit()
    conn.close()

    return jsonify({
        "status": "contacted",
        "lead_id": lead_id
    })
