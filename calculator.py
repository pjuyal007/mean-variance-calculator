def calculate(lst):
    if len(lst) != 9:
        raise ValueError("List must contain nine numbers.")
    arr1 = np.array(lst).reshape(3,3)
    result = {'mean' : [arr1.mean(axis=0).tolist(),arr1.mean(axis=1).tolist(),float(arr1.mean())],
              'variance':[arr1.var(axis=0).tolist(),arr1.var(axis=1).tolist(),float(arr1.var())],
              'standard deviation':[arr1.std(axis=0).tolist(),arr1.std(axis=1).tolist(),float(arr1.std())],
              'max':[arr1.max(axis=0).tolist(),arr1.max(axis=1).tolist(),int(arr1.max())],
              'min':[ arr1.min(axis=0).tolist(),arr1.min(axis=1).tolist(),int(arr1.min())],
              'sum':[arr1.sum(axis=0).tolist(),arr1.sum(axis=1).tolist(),int(arr1.sum())] }
    return result

lst = [0,1,2,3,4,5,6,7,8]
calculate(lst)
