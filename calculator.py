import numpy as np
def calculate(lst):
    arr1 = np.array(lst).reshape(3,3)
    mean1 = arr1.mean(axis=0).tolist()
    mean2 = arr1.mean(axis=1).tolist()
    mean3 = float(arr1.mean())
    lst1 = [mean1,mean2,mean3]
    var1 = arr1.var(axis=0).tolist()
    var2 = arr1.var(axis=1).tolist()
    var3 = float(arr1.var())
    lst2 = [var1,var2,var3]
    std1 = arr1.std(axis=0).tolist()
    std2 = arr1.std(axis=1).tolist()
    std3 = float(arr1.std())
    lst3 = [std1,std2,std3]
    max1 = arr1.max(axis=0).tolist()
    max2 = arr1.max(axis=1).tolist()
    max3 = int(arr1.max())
    lst4 = [max1,max2,max3]
    min1 = arr1.min(axis=0).tolist()
    min2 = arr1.min(axis=1).tolist()
    min3 = int(arr1.min())
    lst5 = [min1,min2,min3]
    sum1 = arr1.sum(axis=0).tolist()
    sum2 = arr1.sum(axis=1).tolist()
    sum3 = int(arr1.sum())
    lst6 = [sum1,sum2,sum3] 
    result = {'mean' : [lst1],
              'variance':[lst2],
              'standard deviation':[lst3],
              'max':[lst4],
              'min':[lst5],
              'sum':[lst6] }
    return result
lst1 = [0,1,2,3,4,5,6,7,8]
calculate(lst)