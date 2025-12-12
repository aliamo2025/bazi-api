from flask import Flask, request, jsonify
from cnlunar import Lunar
import datetime

app = Flask(__name__)

@app.route('/bazi', methods=['GET'])
def get_bazi():
    try:
        year = int(request.args.get('year'))
        month = int(request.args.get('month'))
        day = int(request.args.get('day'))
        hour = int(request.args.get('hour', 12))
        minute = int(request.args.get('minute', 0))
        
        dt = datetime.datetime(year, month, day, hour, minute)
        lunar = Lunar(dt, godType='8char')
        
        return jsonify({
            'bazi': [lunar.year8Char, lunar.month8Char, lunar.day8Char, lunar.twoHour8Char],
            'year_pillar': lunar.year8Char,
            'month_pillar': lunar.month8Char,
            'day_pillar': lunar.day8Char,
            'hour_pillar': lunar.twoHour8Char,
            'note': '精准八字（含节气）'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
