

def calculate_growth( initial_value: float, final_value: float) -> dict:
    if initial_value <=0:
        raise ValueError("Initial value must be greater then zero")
    
    absolute_change = final_value - initial_value

    percentage_change = (absolute_change/initial_value)*100

    return {
        "initial_value": initial_value,
        "final_value": final_value,
        "absolute_change": round(absolute_change, 2),
        "percentage_change": round(percentage_change, 2)
    }
def calculate_cagr(initial_value: float, final_value: float, years:float) -> float:

    if initial_value <= 0:
        raise ValueError("Initial value must be greater than zero.")

    if final_value <=0 :
        raise ValueError("Final value must be greater than zero.")
    
    if years <= 0:
        raise ValueError("Years must be greater than zero.")

    cagr = ((final_value/initial_value)**(1/years)-1)*100

    return round(cagr,2)
    