from flask import Flask, jsonify
import random

app = Flask(__name__)

def generate_sudoku():
    # 9x9 సుడోకు బోర్డును జెనరేట్ చేసే సింపుల్ లాజిక్
    base  = 3
    side  = base*base
    def pattern(r,c): return (base*(r%base)+r//base+c)%side
    def shuffle(s): return random.sample(s,len(s)) 
    rBase = range(base) 
    rows  = [ g*base + r for g in shuffle(rBase) for r in shuffle(rBase) ] 
    cols  = [ g*base + c for g in shuffle(rBase) for c in shuffle(rBase) ]
    nums  = shuffle(range(1,side+1))
    board = [ [nums[pattern(r,c)] for c in cols] for r in rows ]
    return board

@app.route('/')
def home():
    return "Sudoku DevOps Project is Running!"

@app.route('/generate')
def generate():
    grid = generate_sudoku()
    return jsonify({"puzzle": grid})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
