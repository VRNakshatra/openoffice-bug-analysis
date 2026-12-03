<h1>OpenOffice Bug Triage Analysis</h1> <br>
<i>Question</i>: Where do bugs come from in Apache OpenOffice, and how much effort is wasted on reports that never lead to a fix? <br>
Dashboard
<img width="1613" height="905" alt="image" src="https://github.com/user-attachments/assets/6eda34b6-37dd-4022-b5bb-a7c50d171e42" />

<h2>Data</h2>
<b>Source</b> : Apache OpenOffice bug tracker export, 4,553 bug reports created between Aug 2013 and Jan 2019. {from Kaggle} <br>
<b>Data Cleaning</b> : Data cleaning was done in Microsoft Excel. The columns were renamed properly, date format was fixed, merged "PC (x86_64)" into "PC", filled all the blank resolution columns as "Unresolved", dropped "Assignee" column as it was irrelevant, and added helper columns such as months, years, bug age, is_open, duplicate or invalid. <br>
<b>Data Analysis</b> : Bug Analysis was done using SQL queries run through Python(pandas + sqlite) in run_sql.py <br>
<b>Data Visualization</b> : Dashboard created using power BI

<h2>Key Findings</h2>
1. Writer and Calc make up 52% of the bugs i.e 2,383 out of 4,553 bugs. Writer itself has 1,469 bugs. <br>
2. About 32% of the bugs are still open. <br>
3. 37% of the bugs are duplicate and bugs marked as not an issue i.e they come under Resolution == DUPLICATE/NOT_AN_OOO_ISSUE. <br>
4. Components with most serious bugs are ui(60), editing(57),code(46), open-import(41). <br>
5. Major(671 days), Critical(657 days) and Blocker(642 days) have the highest average bug ages. <br>
6. Largest Number of bugs were created in 2014 (1,808 bug) falling to 311 bugs in 2018. <br>

<h2>Recommendations</h2>
<b>1.Improve the bug report form </b> : Prompt users to search for existing reports and explain what counts as an OpenOffice issue, to cut the duplicate and invalid share.<br>
<b>2. Add test coverage where serious bugs cluster</b> : Prioritise ui, editing, code and open-import in Writer and Calc.<br>
<b>3. Review the open backlog</b> : Close, merge or re-prioritise the 1,446 unresolved bugs so effort goes to those that matter.<br>

<h2>Limitations</h2>
1. Bug_age is calculated as Last modified date minus Created date which might not be very accurate(i.e it measures bug age rather than time taken to resolve). <br>
2. Partial data was recorded in the years 2013(from August 2013) to 2019(till January 2019), so the yearly trends can only be considered from year 2014 to 2018.<br>
3.The Power BI dashboard loaded 4,547 of 4,553 rows (99.9%); 6 rows were lost during import. All figures above come from the full 4,553-row analysis, and the dashboard shows the same trends.<br>

<h2>Files</h2>
Openoffice_clean.csv : Cleaned dataset in csv format. <br>
dashboard.png : PowerBI dashboard Screenshot.<br>
run_sql.py : loads the data into SQLite and runs the six analysis queries.<br>
