from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from models import db, EODReport
from datetime import datetime, date
import os

app = Flask(__name__, static_folder='.', static_url_path='')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///eod_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

# Create tables
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return send_file('index.html', mimetype='text/html')

@app.route('/api/reports', methods=['POST'])
def save_report():
    """Save or update today's EOD report"""
    try:
        data = request.json
        agent_name = data.get('agent_name')
        session_date = datetime.strptime(data.get('session_date'), '%Y-%m-%d').date() if data.get('session_date') else date.today()
        
        # Check if report exists for today
        report = EODReport.query.filter_by(
            agent_name=agent_name,
            session_date=session_date
        ).first()
        
        if not report:
            report = EODReport(agent_name=agent_name, session_date=session_date)
        
        # Update stats
        report.session_hours = data.get('session_hours')
        
        # New Leads
        report.new_dials = data.get('new', {}).get('dials', 0)
        report.new_connected = data.get('new', {}).get('connected', 0)
        report.new_conversation = data.get('new', {}).get('conversation', 0)
        report.new_pitched = data.get('new', {}).get('pitched', 0)
        report.new_interested = data.get('new', {}).get('interested', 0)
        report.new_booked = data.get('new', {}).get('booked', 0)
        
        # Redial
        report.redial_dials = data.get('redial', {}).get('dials', 0)
        report.redial_connected = data.get('redial', {}).get('connected', 0)
        report.redial_conversation = data.get('redial', {}).get('conversation', 0)
        report.redial_pitched = data.get('redial', {}).get('pitched', 0)
        report.redial_interested = data.get('redial', {}).get('interested', 0)
        report.redial_booked = data.get('redial', {}).get('booked', 0)
        
        # Follow Up
        report.followup_attempted = data.get('followup', {}).get('attempted', 0)
        report.followup_reached = data.get('followup', {}).get('reached', 0)
        report.followup_moved = data.get('followup', {}).get('moved', 0)
        report.followup_still = data.get('followup', {}).get('still', 0)
        report.followup_dead = data.get('followup', {}).get('dead', 0)
        
        # Interested
        report.interested_attempted = data.get('interested', {}).get('attempted', 0)
        report.interested_reached = data.get('interested', {}).get('reached', 0)
        report.interested_still = data.get('interested', {}).get('still', 0)
        report.interested_booked = data.get('interested', {}).get('booked', 0)
        report.interested_dropped = data.get('interested', {}).get('dropped', 0)
        
        # EOD Questions
        report.q1 = data.get('q1')
        report.q2 = data.get('q2')
        report.q3 = data.get('q3')
        report.q4 = data.get('q4')
        report.q5 = data.get('q5')
        report.q6 = data.get('q6')
        report.rating = data.get('rating')
        report.rating_reason = data.get('rating_reason')
        
        db.session.add(report)
        db.session.commit()
        
        return jsonify({'success': True, 'id': report.id, 'message': 'Report saved successfully'}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/reports/today/<agent_name>', methods=['GET'])
def get_today_report(agent_name):
    """Get today's report for an agent"""
    try:
        today = date.today()
        report = EODReport.query.filter_by(
            agent_name=agent_name,
            session_date=today
        ).first()
        
        if report:
            return jsonify({'success': True, 'report': report.to_dict()}), 200
        else:
            return jsonify({'success': False, 'report': None, 'message': 'No report found for today'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/reports/history/<agent_name>', methods=['GET'])
def get_reports_history(agent_name):
    """Get historical reports for an agent"""
    try:
        limit = request.args.get('limit', 30, type=int)
        reports = EODReport.query.filter_by(agent_name=agent_name).order_by(
            EODReport.session_date.desc()
        ).limit(limit).all()
        
        return jsonify({
            'success': True,
            'reports': [report.to_dict() for report in reports]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/reports/<agent_name>/<date_str>', methods=['GET'])
def get_report_by_date(agent_name, date_str):
    """Get report for specific date"""
    try:
        report_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        report = EODReport.query.filter_by(
            agent_name=agent_name,
            session_date=report_date
        ).first()
        
        if report:
            return jsonify({'success': True, 'report': report.to_dict()}), 200
        else:
            return jsonify({'success': False, 'message': 'Report not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/stats/<agent_name>', methods=['GET'])
def get_agent_stats(agent_name):
    """Get summary stats for an agent"""
    try:
        reports = EODReport.query.filter_by(agent_name=agent_name).all()
        
        if not reports:
            return jsonify({'success': False, 'message': 'No reports found'}), 404
        
        # Calculate totals
        total_dials = sum(r.new_dials + r.redial_dials + r.followup_attempted + r.interested_attempted for r in reports)
        total_conversations = sum(r.new_conversation + r.redial_conversation + r.followup_reached + r.interested_reached for r in reports)
        total_booked = sum(r.new_booked + r.redial_booked + r.interested_booked for r in reports)
        avg_rating = sum(r.rating or 0 for r in reports) / len([r for r in reports if r.rating]) if any(r.rating for r in reports) else 0
        
        return jsonify({
            'success': True,
            'stats': {
                'total_reports': len(reports),
                'total_dials': total_dials,
                'total_conversations': total_conversations,
                'total_booked': total_booked,
                'avg_rating': round(avg_rating, 1),
                'avg_dials_per_session': round(total_dials / len(reports), 1),
                'avg_booked_per_session': round(total_booked / len(reports), 1)
            }
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
