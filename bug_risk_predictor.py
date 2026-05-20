print ("🧪 AI-Based Bug Risk Predictor")
print("="*40)

severity_map ={"low":1, "medium":2, "high":3, "critical":4}
frequency_map={"rare":1, "sometimes":2, "frequent":3}
impact_map={"low":1, "medium":2, "high":3}
user_map={"few":1, "moderate":2, "many":3}

title = input("Enter bug title: ")
severity = input("Enter severity (low/medium/high/critical): ").lower()
frequency = input("Enter frequency (rare/sometimes/frequent): ").lower()
impact = input("Enter impact (low/medium/high): ").lower()
users = input("Enter users affected (few/moderate/many): ").lower()

s=severity_map[severity]
f=frequency_map[frequency]
i= impact_map[impact]
u=user_map[users]

risk_score = 0.4 * s + 0.3 * f + 0.2 * i + 0.1 * u

if risk_score >=3.2:
    priority = "P1-Fix immediately"
elif risk_score >= 2.5:
    priority = "P2 - Fix before release"
elif risk_score >= 1.8:
    priority = "P3 - Schedule for sprint"
else:
    priority ="P4 - Fix when free"

print("\n"+"="*40)
print("prediction report")
print("="*40)
print("Bug Title:" + title)
print("Risk score :"+ str(risk_score))
print("Priority: "+priority)
print("="*40)
