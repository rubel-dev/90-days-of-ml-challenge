import math
import utils.transport
import utils.session
data = [150, 160, 170, 180]
mean = sum(data)/len(data)
variance = sum((x - mean)**2 for x in data)
std = math.sqrt(variance)
normalization =[(x-mean)/std for x in data]
print(normalization)