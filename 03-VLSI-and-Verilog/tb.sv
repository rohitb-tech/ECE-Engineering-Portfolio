module tb;
    reg [3:0] a, b;
    reg [1:0] op;
    wire [3:0] y;
    wire carry, zero;
    integer i, j, k, expected;
    alu dut(a, b, op, y, carry, zero);
    initial begin
        for (k=0; k<4; k=k+1)
            for (i=0; i<16; i=i+1)
                for (j=0; j<16; j=j+1) begin
                    a=i; b=j; op=k; #1;
                    case (k)
                        0: expected=i+j;
                        1: expected=i&j;
                        2: expected=i|j;
                        3: expected=i^j;
                    endcase
                    if ({carry,y} !== expected[4:0] ||
                        zero !== (expected[3:0] == 0))
                        $fatal(1,"op=%d a=%d b=%d",k,i,j);
                end
        $display("PASS 1024 vectors");
        $finish;
    end
endmodule
