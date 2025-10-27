`timescale 1ns/1ps
module tb;
  reg clk = 0;
  reg rst = 1;
  reg [7:0] pattern_in;
  wire [7:0] out_reg;
  simple_core dut(.clk(clk), .rst(rst), .pattern_in(pattern_in), .out_reg(out_reg));
  always #5 clk = ~clk;
  initial begin
    #12 rst = 0;
    pattern_in = 8'h00;
    #10;
    pattern_in = 8'hFF;
    #10;
    pattern_in = 8'hA5;
    #10;
    $display("TB_DONE");
    $finish;
  end
endmodule
