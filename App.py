from flask import Flask, request, jsonify
 
app = Flask(__name__)
 
@app.route("/callback")

def callback():

    # Get the ?code= from the redirect URL

    code = request.args.get("code")

    state = request.args.get("state")
 
    if code:

        print("Received OAuth code:", code)

        return f"""
<h2>OAuth Authorization Code Received</h2>
<p><strong>Code:</strong> {code}</p>
<p>Check your terminal to exchange this code for a token.</p>

        """

    else:

        return "<h2>No authorization code found in the request.</h2>"
 
# Optional: endpoint to test server is running

@app.route("/")

def home():

    return "Flask server is running! Go to /callback after OAuth redirect."
 
if __name__ == "__main__":

    app.run(host="0.0.0.0", port=8080, debug=True)