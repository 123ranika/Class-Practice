# data = open("junk.txt")
# lines = data.readlines()
# for line in lines[3:0]:
#     print(line[0:3])
# data.close()
infile = open("mean_temperature.txt","r")
mean_temps = []
for line in infile:
    data = line.split(' ')
    mean_temp = float(data[3])
    mean_temps.append(mean_temp)
    print(max(mean_temps))
infile.close()
          