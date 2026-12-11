import urllib.request

import urllib.parse

import json

import os



from fastapi import FastAPI

from fastapi.responses import Response, HTMLResponse



from prometheus_client import (

    CollectorRegistry,

    generate_latest,

    CONTENT_TYPE_LATEST

)



from prometheus_client.multiprocess import MultiProcessCollector

from role_policy import ROLE_POLICIES





app = FastAPI(

    title="Intent-Based Campus LAN Monitoring"

)





# ============================================================

# BASIC API

# ============================================================



@app.get("/")

def root():

    return {

        "application": "Intent-Based Campus LAN",

        "status": "running"

    }





@app.get("/status")

def status():

    return {

        "application": "Intent-Based Campus LAN",

        "device": "cat8000v",

        "interface": "GigabitEthernet2",

        "intent": "GUEST campus interface",

        "configuration": "Applied",

        "verification": "Passed",

        "monitoring": "Prometheus"

    }





# ============================================================

# INTENT HISTORY API

# ============================================================



@app.get("/intent-history")

def intent_history():



    history_file = os.path.join(

        os.path.dirname(os.path.dirname(__file__)),

        "intent_history.json"

    )



    try:



        with open(history_file, "r") as file:

            history = json.load(file)



        return {

            "count": len(history),

            "history": history

        }



    except FileNotFoundError:



        return {

            "count": 0,

            "history": []

        }



    except json.JSONDecodeError:



        return {

            "count": 0,

            "history": []

        }





# ============================================================

# PROMETHEUS QUERY

# ============================================================



def get_prometheus_metric(query):



    try:



        url = (

            "http://localhost:9090/api/v1/query?query="

            + urllib.parse.quote(query)

        )



        with urllib.request.urlopen(url, timeout=3) as response:



            data = json.loads(

                response.read().decode()

            )



        results = data["data"]["result"]



        if results:



            return results[0]["value"][1]



        return "0"



    except Exception:



        return "Unavailable"





# ============================================================

# DASHBOARD

# ============================================================



@app.get("/dashboard", response_class=HTMLResponse)

def dashboard():



    # --------------------------------------------------------

    # GET PROMETHEUS METRICS

    # --------------------------------------------------------



    intent_requests = get_prometheus_metric(

        "intent_requests_total"

    )



    intent_success = get_prometheus_metric(

        "intent_success_total"

    )



    intent_failure = get_prometheus_metric(

        "intent_failure_total"

    )



    verification_success = get_prometheus_metric(

        "verification_success_total"

    )



    prometheus_status = get_prometheus_metric(

        'up{job="intent-based-campus"}'

    )





    # --------------------------------------------------------

    # GET LATEST SUCCESSFULLY APPLIED INTENT

    # --------------------------------------------------------



    latest_intent_file = os.path.join(

        os.path.dirname(__file__),

        "..",

        "latest_intent.txt"

    )



    latest_interface = "Not configured"

    latest_intent = "No successful intent yet"

    active_role = "Not detected"
    active_policy = None



    try:



        with open(latest_intent_file, "r") as file:



            data = file.read().strip()



        if "|" in data:



            latest_interface, latest_intent = data.split(

                "|",

                1

            )

            # Detect the campus role from the latest successful intent
            for role, policy in ROLE_POLICIES.items():

                if latest_intent.upper().startswith(role):

                    active_role = role
                    active_policy = policy

                    break




    except FileNotFoundError:



        pass





    # --------------------------------------------------------

    # GET INTENT HISTORY

    # --------------------------------------------------------



    intent_history_file = os.path.join(

        os.path.dirname(os.path.dirname(__file__)),

        "intent_history.json"

    )



    intent_history = []



    try:



        with open(intent_history_file, "r") as file:



            intent_history = json.load(file)



        # Newest request first

        intent_history = list(

            reversed(intent_history)

        )



    except (FileNotFoundError, json.JSONDecodeError):



        intent_history = []





    # --------------------------------------------------------

    # BUILD INTENT HISTORY TABLE

    # --------------------------------------------------------



    history_rows = ""



    for entry in intent_history:



        status = entry.get(

            "status",

            "UNKNOWN"

        )



        if status == "SUCCESS":



            status_class = "success"



        else:



            status_class = "danger"





        history_rows += f"""



        <tr>



            <td>

                {entry.get("time", "")}

            </td>



            <td class="history-intent">

                {entry.get("intent", "")}

            </td>



            <td>



                <span class="badge {status_class}">



                    <span class="dot"></span>



                    {status}



                </span>



            </td>



            <td class="history-message">

                {entry.get("message", "")}

            </td>



        </tr>



        """





    if not history_rows:



        history_rows = """



        <tr>



            <td colspan="4">



                No intent history available.



            </td>



        </tr>



        """





    # --------------------------------------------------------

    # STATUS

    # --------------------------------------------------------



    configuration_status = (



        "Applied"



        if intent_success not in [

            "0",

            "Unavailable"

        ]



        else "Not Applied"



    )





    verification_status = (



        "Passed"



        if verification_success not in [

            "0",

            "Unavailable"

        ]



        else "Not Verified"



    )





    monitoring_status = (



        "Online"



        if prometheus_status == "1"



        else "Offline"



    )





    # --------------------------------------------------------

    # SUCCESS RATE

    # --------------------------------------------------------



    try:



        requests_value = float(

            intent_requests

        )



        success_value = float(

            intent_success

        )



        if requests_value > 0:



            success_rate = round(

                (

                    success_value /

                    requests_value

                ) * 100,

                1

            )



        else:



            success_rate = 0



    except Exception:



        success_rate = 0





    # --------------------------------------------------------
    # BUILD CAMPUS ROLE POLICY TABLE
    # --------------------------------------------------------

    role_rows = ""

    for role, policy in ROLE_POLICIES.items():

        role_rows += f"""
        <tr>

            <td class="role-name">
                {role}
            </td>

            <td>{policy["priority"]}</td>

            <td>{policy["bandwidth"]}</td>

            <td>{policy["security_level"]}</td>

            <td>{policy["internet_access"]}</td>

            <td>{policy["internal_access"]}</td>

            <td>{policy["network_purpose"]}</td>

        </tr>
        """


    # ========================================================

    # HTML

    # ========================================================



    return f"""

<!DOCTYPE html>



<html>



<head>



    <title>Intent-Based Campus LAN</title>



    <meta

        http-equiv="refresh"

        content="5"

    >



    <meta

        name="viewport"

        content="width=device-width, initial-scale=1.0"

    >





    <style>





        * {{



            box-sizing: border-box;



        }}





        body {{



            margin: 0;



            font-family:

                Inter,

                Segoe UI,

                Arial,

                sans-serif;



            background:

                linear-gradient(

                    135deg,

                    #eef2ff,

                    #f8fafc

                );



            color: #172033;



        }}





        /* ==================================================

           MAIN CONTAINER

           ================================================== */



        .container {{



            max-width: 1250px;



            margin: auto;



            padding: 35px;



        }}





        /* ==================================================

           HEADER

           ================================================== */



        .header {{



            background:

                linear-gradient(

                    135deg,

                    #111827,

                    #1e3a8a

                );



            color: white;



            border-radius: 22px;



            padding: 32px 36px;



            margin-bottom: 25px;



            box-shadow:

                0 12px 30px

                rgba(

                    15,

                    23,

                    42,

                    0.18

                );



            display: flex;



            justify-content:

                space-between;



            align-items: center;



            gap: 20px;



        }}





        .header-left h1 {{



            margin:

                0 0 8px 0;



            font-size: 32px;



            letter-spacing:

                -0.5px;



        }}





        .header-left p {{



            margin: 0;



            color: #cbd5e1;



            font-size: 15px;



        }}





        .live {{



            display: flex;



            align-items: center;



            gap: 9px;



            background:

                rgba(

                    255,

                    255,

                    255,

                    0.12

                );



            padding:

                10px 16px;



            border-radius: 30px;



            font-size: 14px;



        }}





        .live-dot {{



            width: 10px;



            height: 10px;



            border-radius: 50%;



            background: #22c55e;



            box-shadow:

                0 0 12px #22c55e;



        }}





        /* ==================================================

           SUMMARY CARDS

           ================================================== */



        .summary-grid {{



            display: grid;



            grid-template-columns:

                repeat(4, 1fr);



            gap: 18px;



            margin-bottom: 25px;



        }}





        .summary-card {{



            background: white;



            border-radius: 18px;



            padding: 22px;



            box-shadow:

                0 6px 20px

                rgba(

                    15,

                    23,

                    42,

                    0.08

                );



            border:

                1px solid #e5e7eb;



        }}





        .summary-title {{



            color: #64748b;



            font-size: 13px;



            text-transform:

                uppercase;



            letter-spacing:

                0.7px;



            margin-bottom: 10px;



        }}





        .summary-value {{



            font-size: 27px;



            font-weight: 700;



            color: #0f172a;



        }}





        .summary-sub {{



            margin-top: 6px;



            font-size: 13px;



            color: #64748b;



        }}





        /* ==================================================

           MAIN GRID

           ================================================== */



        .main-grid {{



            display: grid;



            grid-template-columns:

                1.25fr 0.75fr;



            gap: 20px;



        }}





        .card {{



            background: white;



            border-radius: 20px;



            padding: 26px;



            box-shadow:

                0 6px 20px

                rgba(

                    15,

                    23,

                    42,

                    0.08

                );



            border:

                1px solid #e5e7eb;



        }}





        .card-title {{



            font-size: 19px;



            font-weight: 700;



            margin-bottom: 22px;



        }}





        /* ==================================================

           NETWORK INFORMATION

           ================================================== */



        .info-row {{



            display: flex;



            justify-content:

                space-between;



            align-items: center;



            padding: 14px 0;



            border-bottom:

                1px solid #eef2f7;



        }}





        .info-row:last-child {{



            border-bottom: none;



        }}





        .info-label {{



            color: #64748b;



            font-size: 14px;



        }}





        .info-value {{



            font-weight: 600;



            color: #111827;



            text-align: right;



        }}





        /* ==================================================

           STATUS BADGES

           ================================================== */



        .badge {{



            display: inline-flex;



            align-items: center;



            gap: 7px;



            padding:

                7px 12px;



            border-radius: 20px;



            font-size: 13px;



            font-weight: 600;



        }}





        .success {{



            background: #dcfce7;



            color: #15803d;



        }}





        .danger {{



            background: #fee2e2;



            color: #b91c1c;



        }}





        .dot {{



            width: 7px;



            height: 7px;



            border-radius: 50%;



            background:

                currentColor;



        }}





        /* ==================================================

           METRIC BARS

           ================================================== */



        .metric {{



            margin-bottom: 20px;



        }}





        .metric-header {{



            display: flex;



            justify-content:

                space-between;



            margin-bottom: 8px;



            font-size: 14px;



        }}





        .metric-name {{



            color: #475569;



        }}





        .metric-value {{



            font-weight: 700;



        }}





        .bar {{



            height: 9px;



            background:

                #e2e8f0;



            border-radius: 20px;



            overflow: hidden;



        }}





        .bar-fill {{



            height: 100%;



            background:

                linear-gradient(

                    90deg,

                    #2563eb,

                    #22c55e

                );



            border-radius: 20px;



        }}





        /* ==================================================

           CAMPUS ROLE POLICIES

           ================================================== */

        .role-card {{

            margin-top: 20px;

        }}


        .role-table-wrapper {{

            width: 100%;

            overflow-x: auto;

        }}


        .role-table {{

            width: 100%;

            border-collapse: collapse;

            min-width: 850px;

        }}


        .role-table th {{

            text-align: left;

            padding: 13px 14px;

            background: #f8fafc;

            color: #64748b;

            font-size: 12px;

            text-transform: uppercase;

            letter-spacing: 0.5px;

            border-bottom: 1px solid #e5e7eb;

        }}


        .role-table td {{

            padding: 14px;

            color: #334155;

            font-size: 13px;

            border-bottom: 1px solid #eef2f7;

        }}


        .role-table tr:last-child td {{

            border-bottom: none;

        }}


        .role-name {{

            font-weight: 700;

            color: #111827;

        }}


        .active-role-card {{

            margin-top: 20px;

        }}


        .active-role {{

            font-size: 26px;

            font-weight: 800;

            color: #1e3a8a;

            margin-bottom: 18px;

        }}


        .policy-grid {{

            display: grid;

            grid-template-columns: repeat(2, 1fr);

            gap: 12px;

        }}


        .policy-item {{

            background: #f8fafc;

            border-radius: 12px;

            padding: 14px;

        }}


        .policy-label {{

            font-size: 11px;

            color: #64748b;

            text-transform: uppercase;

            margin-bottom: 5px;

        }}


        .policy-value {{

            font-size: 14px;

            font-weight: 700;

            color: #111827;

        }}


        /* ==================================================

           INTENT HISTORY

           ================================================== */



        .history-card {{



            margin-top: 20px;



            background: white;



            border-radius: 20px;



            padding: 26px;



            box-shadow:

                0 6px 20px

                rgba(

                    15,

                    23,

                    42,

                    0.08

                );



            border:

                1px solid #e5e7eb;



            overflow-x: auto;



        }}





        .history-table {{



            width: 100%;



            border-collapse:

                collapse;



            font-size: 13px;



        }}





        .history-table th {{



            text-align: left;



            color: #64748b;



            font-size: 12px;



            text-transform:

                uppercase;



            letter-spacing:

                0.5px;



            padding: 12px;



            border-bottom:

                1px solid #e2e8f0;



        }}





        .history-table td {{



            padding: 14px 12px;



            border-bottom:

                1px solid #eef2f7;



            vertical-align: top;



        }}





        .history-table tr:last-child td {{



            border-bottom: none;



        }}





        .history-intent {{



            font-weight: 600;



            color: #111827;



        }}





        .history-message {{



            color: #64748b;



        }}





        /* ==================================================

           RESPONSIVE

           ================================================== */



        @media(max-width: 900px) {{



            .summary-grid {{



                grid-template-columns:

                    repeat(2, 1fr);



            }}





            .main-grid {{



                grid-template-columns: 1fr;



            }}





            .header {{



                flex-direction: column;



                align-items: flex-start;



            }}



        }}





        @media(max-width: 600px) {{



            .container {{



                padding: 15px;



            }}





            .summary-grid {{



                grid-template-columns: 1fr;



            }}



        }}





    </style>



</head>





<body>





<div class="container">





    <!-- ================================================

         HEADER

         ================================================ -->



    <div class="header">



        <div class="header-left">



            <h1>

                Intent-Based Campus LAN

            </h1>



            <p>

                Intelligent Network Configuration &

                Real-Time Monitoring

            </p>



        </div>





        <div class="live">



            <span class="live-dot"></span>



            System Live



        </div>



    </div>





    <!-- ================================================

         SUMMARY

         ================================================ -->



    <div class="summary-grid">





        <div class="summary-card">



            <div class="summary-title">

                Intent Requests

            </div>



            <div class="summary-value">

                {intent_requests}

            </div>



            <div class="summary-sub">

                Total requests processed

            </div>



        </div>





        <div class="summary-card">



            <div class="summary-title">

                Successful Intents

            </div>



            <div class="summary-value">

                {intent_success}

            </div>



            <div class="summary-sub">

                Successfully configured

            </div>



        </div>





        <div class="summary-card">



            <div class="summary-title">

                Verification

            </div>



            <div class="summary-value">

                {verification_success}

            </div>



            <div class="summary-sub">

                Successful verifications

            </div>



        </div>





        <div class="summary-card">



            <div class="summary-title">

                Success Rate

            </div>



            <div class="summary-value">

                {success_rate}%

            </div>



            <div class="summary-sub">

                Intent processing rate

            </div>



        </div>





    </div>





    <!-- ================================================

         MAIN INFORMATION

         ================================================ -->



    <div class="main-grid">





        <!-- NETWORK INFORMATION -->



        <div class="card">



            <div class="card-title">

                Network Configuration

            </div>





            <div class="info-row">



                <span class="info-label">

                    Device

                </span>



                <span class="info-value">

                    cat8000v

                </span>



            </div>





            <div class="info-row">



                <span class="info-label">

                    Interface

                </span>



                <span class="info-value">

                    {latest_interface}

                </span>



            </div>





            <div class="info-row">



                <span class="info-label">

                    Network Intent

                </span>



                <span class="info-value">

                    {latest_intent}

                </span>



            </div>





            <div class="info-row">



                <span class="info-label">

                    Configuration

                </span>



                <span class="badge success">



                    <span class="dot"></span>



                    {configuration_status}



                </span>



            </div>





            <div class="info-row">



                <span class="info-label">

                    Verification

                </span>



                <span class="badge success">



                    <span class="dot"></span>



                    {verification_status}



                </span>



            </div>





            <div class="info-row">



                <span class="info-label">

                    Monitoring

                </span>



                <span class="badge success">



                    <span class="dot"></span>



                    {monitoring_status}



                </span>



            </div>





        </div>





        <!-- SYSTEM METRICS -->



        <div class="card">



            <div class="card-title">

                System Metrics

            </div>





            <div class="metric">



                <div class="metric-header">



                    <span class="metric-name">

                        Successful Intents

                    </span>



                    <span class="metric-value">

                        {intent_success}

                    </span>



                </div>





                <div class="bar">



                    <div

                        class="bar-fill"

                        style="

                            width:

                            {min(success_rate, 100)}%;

                        "

                    >

                    </div>



                </div>



            </div>





            <div class="metric">



                <div class="metric-header">



                    <span class="metric-name">

                        Failed Intents

                    </span>



                    <span class="metric-value">

                        {intent_failure}

                    </span>



                </div>





                <div class="bar">



                    <div

                        class="bar-fill"

                        style="

                            width:

                            {

                                min(

                                    float(intent_failure) * 10

                                    if intent_failure

                                    not in ['Unavailable']

                                    else 0,

                                    100

                                )

                            }%;

                        "

                    >

                    </div>



                </div>



            </div>





            <div class="metric">



                <div class="metric-header">



                    <span class="metric-name">

                        Verifications

                    </span>



                    <span class="metric-value">

                        {verification_success}

                    </span>



                </div>





                <div class="bar">



                    <div

                        class="bar-fill"

                        style="

                            width:

                            {

                                min(

                                    float(

                                        verification_success

                                    ) * 20

                                    if verification_success

                                    not in ['Unavailable']

                                    else 0,

                                    100

                                )

                            }%;

                        "

                    >

                    </div>



                </div>



            </div>





        </div>





    </div>





    <!-- ================================================

         CAMPUS ROLE POLICIES

         ================================================ -->



    <div class="card role-card">



        <div class="card-title">

            Campus Role & Network Policies

        </div>



        <div class="role-table-wrapper">



            <table class="role-table">



                <thead>



                    <tr>

                        <th>Role</th>

                        <th>Priority</th>

                        <th>Bandwidth</th>

                        <th>Security</th>

                        <th>Internet</th>

                        <th>Internal Access</th>

                        <th>Purpose</th>

                    </tr>



                </thead>



                <tbody>

                    {role_rows}

                </tbody>



            </table>



        </div>



    </div>





    <!-- ================================================

         ACTIVE CAMPUS ROLE

         ================================================ -->



    <div class="card active-role-card">



        <div class="card-title">

            Active Campus Role

        </div>



        <div class="active-role">

            {active_role}

        </div>



        <div class="policy-grid">



            <div class="policy-item">

                <div class="policy-label">

                    Priority

                </div>

                <div class="policy-value">

                    {active_policy["priority"] if active_policy else "-"}

                </div>

            </div>



            <div class="policy-item">

                <div class="policy-label">

                    Bandwidth

                </div>

                <div class="policy-value">

                    {active_policy["bandwidth"] if active_policy else "-"}

                </div>

            </div>



            <div class="policy-item">

                <div class="policy-label">

                    Security Level

                </div>

                <div class="policy-value">

                    {active_policy["security_level"] if active_policy else "-"}

                </div>

            </div>



            <div class="policy-item">

                <div class="policy-label">

                    Internet Access

                </div>

                <div class="policy-value">

                    {active_policy["internet_access"] if active_policy else "-"}

                </div>

            </div>



            <div class="policy-item">

                <div class="policy-label">

                    Internal Access

                </div>

                <div class="policy-value">

                    {active_policy["internal_access"] if active_policy else "-"}

                </div>

            </div>



            <div class="policy-item">

                <div class="policy-label">

                    Network Purpose

                </div>

                <div class="policy-value">

                    {active_policy["network_purpose"] if active_policy else "-"}

                </div>

            </div>



        </div>



    </div>



    <!-- ================================================

         INTENT HISTORY

         ================================================ -->



    <div class="history-card">



        <div class="card-title">

            Intent History

        </div>





        <table class="history-table">



            <thead>



                <tr>



                    <th>

                        Time

                    </th>



                    <th>

                        Network Intent

                    </th>



                    <th>

                        Status

                    </th>



                    <th>

                        Result

                    </th>



                </tr>



            </thead>





            <tbody>



                {history_rows}



            </tbody>



        </table>



    </div>





</div>





</body>



</html>

"""





# ============================================================

# PROMETHEUS METRICS ENDPOINT

# ============================================================



@app.get("/metrics")

def metrics():



    registry = CollectorRegistry()



    MultiProcessCollector(registry)



    return Response(

        content=generate_latest(registry),

        media_type=CONTENT_TYPE_LATEST

    )