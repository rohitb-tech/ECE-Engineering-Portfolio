module alu(input [3:0] a, b, input [1:0] op,
           output reg [3:0] y, output reg carry, output zero);
    always @* begin
        carry = 1'b0;
        case (op)
            2'd0: {carry,y} = {1'b0,a} + {1'b0,b};
            2'd1: y = a & b;
            2'd2: y = a | b;
            2'd3: y = a ^ b;
            default: y = 4'bxxxx;
        endcase
    end
    assign zero = (y == 4'd0);
endmodule
