`timescale 1ns / 1ps
module fsm_emergency_controller(
    input clk,
    input reset,
    input emergency,       // 1 = fire, 0 = normal
    output reg [1:0] signal // 00 = RED, 10 = GREEN
);

    reg [1:0] state;
    parameter NORMAL    = 2'b10;  // GREEN
    parameter EMERGENCY = 2'b00;  // RED

    always @(posedge clk or posedge reset) begin
        if (reset)
            state <= NORMAL;
        else begin
            case (emergency)
                1'b0: state <= NORMAL;
                1'b1: state <= EMERGENCY;
            endcase
        end
    end

    always @(*) begin
        case (state)
            NORMAL:    signal = 2'b10; // GREEN
            EMERGENCY: signal = 2'b00; // RED
            default:   signal = 2'b10; // default to GREEN
        endcase
    end
endmodule
