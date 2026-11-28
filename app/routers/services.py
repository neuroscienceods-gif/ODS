from math import radians, sin, cos, asin, sqrt
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import HealthService
from app.schemas import HealthServiceOut

router = APIRouter(prefix="/services", tags=["Rede de atenção"])

def distance_km(lat1, lon1, lat2, lon2):
    dlat, dlon = radians(lat2-lat1), radians(lon2-lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
    return 6371 * 2 * asin(sqrt(a))

@router.get("", response_model=list[HealthServiceOut])
def list_services(
    city: str | None = Query(None, min_length=2, max_length=100),
    service_type: str | None = Query(None),
    latitude: float | None = Query(None, ge=-90, le=90),
    longitude: float | None = Query(None, ge=-180, le=180),
    radius_km: float = Query(25, gt=0, le=200),
    db: Session = Depends(get_db),
):
    if (latitude is None) != (longitude is None):
        raise HTTPException(400, "Informe latitude e longitude juntas.")
    query = db.query(HealthService).filter(HealthService.active.is_(True))
    if city:
        query = query.filter(HealthService.city.ilike(f"%{city}%"))
    if service_type:
        query = query.filter(HealthService.service_type.ilike(f"%{service_type}%"))
    rows = query.all()
    if latitude is not None:
        rows = [r for r in rows if distance_km(latitude, longitude, r.latitude, r.longitude) <= radius_km]
        rows.sort(key=lambda r: distance_km(latitude, longitude, r.latitude, r.longitude))
    return rows
