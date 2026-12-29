"""Differential-drive line tracking with a synthetic five-sensor array."""
def command(sensors):
    if len(sensors) != 5 or any(x not in (0,1) for x in sensors):
        raise ValueError("Expected five binary sensors")
    if sum(sensors) in (0,5):
        return 0,0
    error = sum((i-2)*v for i,v in enumerate(sensors))/sum(sensors)
    correction = round(45*error)
    return 130+correction,130-correction


if __name__ == "__main__":
    for mask in range(32):
        row = [(mask >> i)&1 for i in range(5)]
        left,right = command(row)
        assert 0 <= left <= 255 and 0 <= right <= 255
        assert command(row[::-1]) == (right,left)
    for row,expected in [("00000",(0,0)),("10000",(40,220)),
                         ("00100",(130,130)),("00001",(220,40)),
                         ("11111",(0,0))]:
        pair = command(list(map(int,row)))
        assert pair == expected
        print(row, pair)
