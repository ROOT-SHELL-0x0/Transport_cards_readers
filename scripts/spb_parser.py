from datetime import datetime, timedelta


data="""Block 0: 34 8C B4 59 0D E5 66 84 D7 00 00 00 00 00 00 00
Block 1: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 2: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 3: EC 29 80 6D 97 38 7C 37 88 00 FB F2 25 DC 5D 58
Block 4: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 5: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 6: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 7: A8 26 07 B0 1C 0D 7C 37 88 00 29 10 98 9B 68 80
Block 8: 3D 3E 3D 34 23 00 00 00 55 43 59 26 00 00 00 00
Block 9: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 10: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 11: 2A A0 5E D1 85 6F 78 77 88 FF EA AC 88 E5 DC 99
Block 12: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 13: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 14: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 15: 2A A0 5E D1 85 6F 78 77 88 FF EA AC 88 E5 DC 99
Block 16: 42 13 50 34 DE 29 62 37 C2 00 00 00 00 00 14 FC
Block 17: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 18: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 19: 73 06 8F 11 8C 13 78 77 88 00 2B 7F 32 53 FA C5
Block 20: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 21: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 22: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 23: FB C2 79 3D 54 0B 7C 37 88 00 D3 A2 97 DC 26 98
Block 24: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 25: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 26: FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
Block 27: 2A A0 5E D1 85 6F 78 77 88 FF EA AC 88 E5 DC 99
Block 28: 45 D3 D0 34 DE 29 62 37 C2 00 00 00 00 00 11 44
Block 29: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 30: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 31: AE 3D 65 A3 DA D4 78 77 88 00 0F 1C 63 01 3D BA
Block 32: 45 DB 10 34 DE 29 6E 2C 93 95 27 DC 4F 20 08 00
Block 33: 00 00 00 00 00 07 53 00 00 00 00 00 0E D5 EC CC
Block 34: 00 00 00 00 00 07 53 00 00 00 00 00 0E D5 EC CC
Block 35: A7 3F 5D C1 D3 33 78 77 88 00 E3 51 73 49 4A 81
Block 36: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 37: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 38: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 39: 69 A3 2F 1C 2F 19 78 77 88 00 6B 8B D9 86 07 63
Block 40: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 41: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 42: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 43: 9B EC DF 3D 92 73 7C 37 88 00 F8 49 34 07 79 9D
Block 44: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 45: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 46: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 47: 08 B3 86 46 32 29 7C 37 88 00 5E FB AE CE F4 6B
Block 48: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 49: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 50: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 51: CD 4C 61 C2 6E 3D 7C 37 88 00 31 C7 61 0D E3 B0
Block 52: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 53: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 54: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 55: A8 26 07 B0 1C 0D 7C 37 88 00 29 10 98 9B 68 80
Block 56: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 57: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 58: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 59: 0E 8F 64 34 0B A4 7C 37 88 00 4A CE C1 20 5D 75
Block 60: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 61: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 62: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
Block 63: 2A A0 5E D1 85 6F 78 77 88 FF EA AC 88 E5 DC 99""".split("\n")

data_dict={}


for pos,line in enumerate(data):
	data_dict[line.split(":")[0]]=line.split(":")[1][1:]






class reader:

	@staticmethod
	def get_delta(time):
		date=time[:-7].split()[0].split("-")
		time=time[:-7].split()[1].split(":")

		date_obj=datetime(year=int(date[0]),month=int(date[1]),day=int(date[2]),hour=int(time[0]),minute=int(time[1]),second=int(time[2]))
		start=datetime.strptime("1 Jan 2010", "%d %b %Y")
		delta=date_obj-start

		minute_in_day=60*24
		delta=delta.days*minute_in_day+int(time[0])*60+int(time[1])
		return (delta)
		# print(datetime.strptime("1 Jan 2010", "%d %b %Y") + timedelta(minutes=delta))



	@staticmethod
	def get_balance():
		global data_dict
		data=list(data_dict.values())[16][:11]
		data="".join([x for x in data.split()[::-1]])
		print(f"Balance:{int(data,16)//100}")

	@staticmethod
	def get_aquired():
		global data_dict
		data=list(data_dict.values())[18][24:33]
		data="".join([x for x in data.split()[::-1]])
		print(f"Aquired:{int(data,16)//100}")

	@staticmethod
	def get_date():
		global data_dict
		data=list(data_dict.values())[18][6:14]
		data="".join([x for x in data.split()[::-1]])
		data=int(data,16)
		print (f"Date:{datetime.strptime("1 Jan 2010", "%d %b %Y") + timedelta(minutes=data)}")

	@staticmethod
	def get_fare():
		data=list(data_dict.values())[20][18:23].split()[::-1]
		data="".join([x for x in data])
		print(f"Last fare:{int(data,16)//100}")

class writer:
	@staticmethod
	def set_balance():
		global data_dict
		data=list(data_dict.values())[16]
		new_balance=int(input("New balance:"))*100
		new_balance=new_balance.to_bytes(4,byteorder="little").hex().upper()
		ready_kostyl=""
		for pos in range(0,len(new_balance),2):
			ready_kostyl+=new_balance[pos:pos+2]+" "

		ready_data=ready_kostyl+data[12:]


		data_dict["Block 16"]=ready_data
		data_dict["Block 17"]=ready_data

	@staticmethod
	def set_aquired():
		global data_dict
		data=list(data_dict.values())[18]
		new_aquired=int(input("New aquired:"))*100

		new_aquired=new_aquired.to_bytes(3,byteorder="little").hex().upper()
		ready_kostyl=""
		for pos in range(0,len(new_aquired),2):
			ready_kostyl+=new_aquired[pos:pos+2]+" "

		ready_data=data[:24]+ready_kostyl+data[33:]

		data_dict['Block 18']=ready_data

	@staticmethod
	def set_date():
		delta=reader.get_delta(str(datetime.now()))
		data=list(data_dict.values())[18][6:14]
		#print(data)
		ready_kostyl=delta.to_bytes(3,byteorder="little").hex().upper()
		ready_data=""
		for pos in range(0,len(ready_kostyl),2):
			ready_data+=ready_kostyl[pos:pos+2]+" "
		
		ready_data=data_dict["Block 18"][:6]+ready_data+data_dict["Block 18"][15:]
		data_dict["Block 18"]=ready_data


	@staticmethod
	def set_fare():
		data=list(data_dict.values())[20]
		new_fare=(int(input("New fare:"))*100).to_bytes(2,byteorder="little").hex()

		ready_fare=""
		for pos in range(0,len(new_fare),2):
			ready_fare+=new_fare[pos:pos+2]+" "

		ready_data=data_dict["Block 20"][:18]+ready_fare+data_dict['Block 20'][24:]
		data_dict["Block 20"]=ready_data




	
	@staticmethod
	def get_flipper_data():
		global data_dict
		for key in data_dict.keys():
			print(key+": "+ data_dict[key])






reader.get_balance()
reader.get_aquired()
reader.get_date()
reader.get_fare()

# writer.set_balance()
# writer.set_aquired()
# writer.set_date()
# writer.set_fare()

# writer.get_flipper_data()


# reader.get_balance()
# reader.get_aquired()
# reader.get_date()