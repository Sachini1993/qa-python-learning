print ("Bug Seviority Checker:")

title = input("Enter bug Title:")
severity = input("Enter bug severity(High/Low/mediam/):")
severity=severity.lower()

if severity == "critical" :
    Priority = "P1"
elif severity == "high":
    Priority = "P2"
elif severity == "mediam":
    Priority="P3"
elif severity=="low":
    Priority ="P4"
else: 
    Priority="invalid"

print("Bug Title:"+title)
print("Severity:"+severity)
print("Priority:"+Priority)