import sqlite3
import pandas as pd

df = pd.read_csv("Openoffice_clean.csv")
conn = sqlite3.connect("bugs.db")
df.to_sql("bugs", conn, if_exists="replace", index=False)

queries = {
 "Bugs by product": """
   SELECT Product, COUNT(*) AS total_bugs FROM bugs
   GROUP BY Product ORDER BY total_bugs DESC;""",
 "Open vs closed": """
   SELECT Is_Open, COUNT(*) AS bug_count FROM bugs GROUP BY Is_Open;""",
 "Duplicate/invalid %": """
   SELECT ROUND(100.0 * SUM(CASE WHEN Is_Duplicate_Or_Invalid='Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_wasted FROM bugs;""",
 "Serious bugs by component": """
   SELECT Component, COUNT(*) AS serious_bugs FROM bugs
   WHERE Severity IN ('Critical','Blocker')
   GROUP BY Component ORDER BY serious_bugs DESC LIMIT 10;""",
 "Monthly trend": """
   SELECT Created_Year, Created_Month, COUNT(*) AS bugs_created FROM bugs
   GROUP BY Created_Year, Created_Month ORDER BY Created_Year, Created_Month;""",
 "Avg bug age by severity": """
   SELECT Severity, ROUND(AVG(Bug_Age_Days),0) AS avg_age_days FROM bugs
   GROUP BY Severity ORDER BY avg_age_days DESC;""",
}

for title, q in queries.items():
    print("\n==", title, "==")
    print(pd.read_sql_query(q, conn).to_string(index=False))
conn.close()