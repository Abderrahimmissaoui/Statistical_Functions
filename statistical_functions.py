import numpy as np

def calculate_mean(data):
    #calculating mean
    return sum(data) / len(data)
    
def calculate_median(data):
    #calculating median
    sorted_data = sorted(data)
    n = len(data)

    if n % 2 == 0 :
        #if items count was even
        med1 = sorted_data[n// 2 - 1]
        med2 = sorted_data[n//2] 

        return (med1 + med2) / 2
    else:
        return sorted_data[n// 2]

def calculate_variance(data):
    #calculating var
    mean = calculate_mean(data)
    square_diff = [(x - mean) ** 2 for x in data]

    return sum(square_diff) / len(data)

def calculate_std_deviation(data):
    #calculating var
    return calculate_variance(data) ** 0.5

#exercise
#data
np.random.seed(5)
data = np.random.randint(0, 100, 20)

#conparing the results of the functions
print(f"mean: {calculate_mean(data)}, np.mean: {np.mean(data)}")
print(f"\nmedian: {calculate_median(data)}, np.median: {np.median(data)}")
print(f"\nvariance: {calculate_variance(data)}, np.var: {np.var(data)}")
print(f"\nstd: {calculate_std_deviation(data)}, np.std: {np.std(data)}")





