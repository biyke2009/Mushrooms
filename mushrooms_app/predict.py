from fastapi import APIRouter, FastAPI
from pydantic import BaseModel
import joblib
import os

mushrooms_app = FastAPI()

model=joblib.load('../model.pkl')
scaler=joblib.load('../scaler.pkl')

predict_router=APIRouter(prefix='/prefix',tags=['Predict Price'])

class MushroomSchema(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_type: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str

@predict_router.post('/predict')
async def predict_price(mushrooms:MushroomSchema):
    mushrooms_dict= mushrooms.dict()

    new_cap_shape= mushrooms_dict.pop('cap-shape')
    new_cap_shape=[
        1 if new_cap_shape =='cap-surfac' else 0,
        1 if new_cap_shape == 'cap-color' else 0,]


    new_bruises = mushrooms_dict.pop('bruises')
    new_bruises=[
        1 if new_bruises == 'bruises' else 0,
    ]

    new_odor= mushrooms_dict.pop('odor')
    new_odor=[
        1 if new_odor == 'bruises' else 0,
    ]

    new_gill_attachment= mushrooms_dict.pop('gill_attachment')
    new_gill_attachment=[
        1 if new_gill_attachment == 'gill-spacing' else 0,
        1 if new_gill_attachment == 'gill-size' else 0,
        1 if new_gill_attachment == 'gill-color' else 0,
    ]
    new_stalk_shape=mushrooms_dict.pop('stalk_shape')
    new_stalk_shape=[
        1 if new_stalk_shape == 'stalk-root' else 0,
        1 if new_stalk_shape == 'stalk-surface-above-ring' else 0,
        1 if new_stalk_shape == 'stalk-surface-below-ring' else 0,
        1 if new_stalk_shape == 'stalk-color-above-ring' else 0,
        1 if new_stalk_shape == 'stalk-color-below-ring' else 0,
    ]

    new_veil_type=mushrooms_dict.pop('veil_type')
    new_veil_type=[
        1 if new_veil_type == 'veil-color' else 0,
    ]

    new_ring_number=mushrooms_dict.pop('ring_number')
    new_ring_number=[
        1 if new_ring_number == 'ring-type' else 0,
    ]

    new_spore_print_color0_1=mushrooms_dict.pop('spore_print_color')
    new_spore_print_color0_1=[
        1 if new_spore_print_color0_1 == 'spore_print_color' else 0,
    ]

    new_population0_1=mushrooms_dict.pop('population')
    new_population0_1=[
        1 if new_population0_1 == 'population' else 0,

    ]

    new_habitat0_1=mushrooms_dict.pop('habitat')
    new_habitat0_1=[
        1 if new_habitat0_1 == 'habitat' else 0,

    ]

    features = (list(mushrooms_dict.values()) + new_stalk_shape + new_cap_shape +
                new_odor + new_bruises + new_habitat0_1 + new_veil_type +
                new_ring_number + new_spore_print_color0_1 + new_gill_attachment+new_population0_1)
    scaled_data = scaler.transform([features])
    pred = model.predict(scaled_data)

    return {"predicted_price": float(pred[0])}

