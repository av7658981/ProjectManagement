conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=SHDC;"
    "DATABASE=ProjectManagement;"
    "UID=sa;"
    "PWD=102030;"
    "TrustServerCertificate=yes;"
)

SECRET_KEY="my_program"
ALGORITHM="HS256"


per={
    "admin":[
        {"path":"/users","method":"ALL"},
        {"path":"/users/exist","method":"GET"},
        {"path":"/tasks/status","method":"PUT"},
        {"path":"/tasks/taskOnerId","method":"PUT"},
        {"path":"/projects","method":"ALL"},
        {"path":"/tasks","method":"ALL"},
        {"path": "/notes", "method": "GET"},
        {"path":"/report/","method":"ALL"},

    ],
    "developer":[
        #צפיה במשימות פתוחות
        #צפיה במשימות שבאחראיותו
        {"path": "/notes", "method": "POST"},
        {"path": "/tasks/taskOnerId", "method": "PUT"},
        {"path": "/tasks/status", "method": "PUT"},
        {"path": "/notes", "method": "GET"},
        {"path":"/report/","method":"ALL"},
        {"path":"/users/exist","method":"ALL"}

    ],
    "viewer":[
        {"path":"/projects","method":"GET"},
        {"path":"/tasks","method":"GET"},
        {"path":"/report/","method":"ALL"},
        {"path":"/users/exist","method":"ALL"}
    ] }

NumberPermit={"admin":1,"developer":2,"viewer":3}