from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from dependency import get_db
from schemas.request import HelpRequestCreate, HelpRequest
from models.request import HelpRequest as HelpRequestModel
from models.patient import Patient
from models.doctor import Doctor


router = APIRouter(prefix="/help_requests", tags=["help_requests"])


@router.post("/", response_model=HelpRequest)
def create_help_request(hr_in: HelpRequestCreate, db: Session = Depends(get_db)):
 

    patient = db.query(Patient).filter(Patient.patient_id == hr_in.patient_id).first()
    if not patient:
        raise HTTPException(status_code=400, detail="Invalid patient_id")
    

  
    doctor = db.query(Doctor).filter(Doctor.doctor_id == hr_in.doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=400, detail="Invalid doctor_id")

    help_request = HelpRequestModel(**hr_in.dict())
    db.add(help_request)
    db.commit()
    db.refresh(help_request)
    return help_request
   



@router.get("/{request_id}", response_model=HelpRequest)
def get_help_request(request_id: int, db: Session = Depends(get_db)):
    help_request = db.query(HelpRequestModel).filter(HelpRequestModel.request_id == request_id).first()
    if not help_request:
        raise HTTPException(status_code=404, detail="Help request not found")
    return help_request




@router.put("/{request_id}", response_model=HelpRequest)
def update_help_request(request_id: int, data: HelpRequestCreate, db: Session = Depends(get_db)):
    help_request = db.query(HelpRequestModel).filter(HelpRequestModel.request_id == request_id).first()
    if not help_request:
        raise HTTPException(status_code=404, detail="Help request not found")
    for key, value in data.dict().items():
        setattr(help_request, key, value)

        db.commit()
        db.refresh(help_request)
        return help_request




@router.delete("/{request_id}", status_code=204)
def delete_help_request(request_id: int, db: Session = Depends(get_db)):
    help_request = db.query(HelpRequestModel).filter(HelpRequestModel.request_id == request_id).first()

    if not help_request:
        raise HTTPException(status_code=404, detail="Help request not found")
    db.delete(help_request)
    db.commit()
    return {"user delete  succufully"}
   
      


