var express = require("express");
var app = express();

app.post("/forward_call/", function (req, res) {
  var plivo = require("plivo");
  var response = plivo.Response();
  var dial = response.addDial();

  dial.addNumber("8861522044");
  res.send(response.toXML());
});

app.set("port", process.env.PORT || 80);
app.listen(app.get("port"), function () {
  console.log("Node app is running on port", app.get("port"));
});
