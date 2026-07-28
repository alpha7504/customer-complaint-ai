from app.models.complaint import Complaint


def save_complaint(db, data):
    complaint = Complaint(**data)

    db.add(complaint)
    db.commit()
    db.refresh(complaint)

    return complaint