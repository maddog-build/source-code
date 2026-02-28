from backend.data.courses import KERALA_COURSES

def recommend_career(score):
    if score >= 160:
        return "Engineering / Technology", KERALA_COURSES["Engineering"]
    elif score >= 130:
        return "Medical / Healthcare", KERALA_COURSES["Medical"]
    elif score >= 100:
        return "Commerce / Management", KERALA_COURSES["Commerce"]
    else:
        return "Arts / Science", KERALA_COURSES["Arts"]