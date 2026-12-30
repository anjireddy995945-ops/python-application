
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'my-event-registration-secret'

# Store registrations temporarily in memory
event_registrations = []


@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':

        full_name = request.form.get('name', '').strip()
        email_id = request.form.get('email', '').strip()
        selected_event = request.form.get('event', '').strip()

        if not full_name or not email_id or not selected_event:
            flash('Please complete all the fields!', 'error')

        else:
            participant = {
                'name': full_name,
                'email': email_id,
                'event': selected_event
            }

            event_registrations.append(participant)

            flash(
                f'Congratulations {full_name}! Your registration is successful.',
                'success'
            )

            return redirect(url_for('home'))

    return render_template(
        'index.html',
        registrations=event_registrations
    )


@app.route('/health')
def health_check():
    return {
        'status': 'healthy',
        'message': 'Event Registration Application is running!'
    }, 200


@app.route('/about')
def about():
    return 'Welcome to the Event Registration Portal!'


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=7002,
        debug=False
    )
