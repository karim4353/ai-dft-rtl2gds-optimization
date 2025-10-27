// Synthetic small core with a few registers and simple combinational logic.
// Designed for demo/testbench and pattern toggling.
module simple_core(
    input clk,
    input rst,
    input [7:0] pattern_in,
    output [7:0] out_reg
);
    reg [7:0] r0, r1, r2;
    wire [7:0] a, b, c;
    assign a = r0 ^ pattern_in;
    assign b = r1 & pattern_in;
    assign c = r2 + pattern_in;
    always @(posedge clk or posedge rst) begin
        if (rst) begin
            r0 <= 8'd0;
            r1 <= 8'd0;
            r2 <= 8'd0;
        end else begin
            r0 <= a;
            r1 <= b;
            r2 <= c;
        end
    end
    assign out_reg = r0 ^ r1 ^ r2;
endmodule
