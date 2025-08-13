from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, RadioField, SubmitField
from wtforms.validators import DataRequired, Email

app = Flask(__name__)
app.secret_key = "bug_report_secret"

# Form definition
class BugReportForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    description = TextAreaField("Bug Description", validators=[DataRequired()])
    severity = RadioField("Severity", choices=[("low", "Low"), ("medium", "Medium"), ("high", "High")],
                          validators=[DataRequired()])
    submit = SubmitField("Submit Bug")

@app.route("/", methods=["GET", "POST"])
def report_bug():
    form = BugReportForm()
    if form.validate_on_submit():
        severity = form.severity.data

        if severity == "high":
            flash("High severity bug reported. Our team will address it ASAP.", "danger")
        elif severity == "medium":
            flash("Medium severity bug submitted. Thank you!", "warning")
        else:
            flash("Low severity bug noted. Thanks for the feedback!", "info")

        return redirect(url_for("report_bug"))

    return render_template("bug_report.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
