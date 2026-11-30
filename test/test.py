import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles

@cocotb.test()
async def test_project(dut):
    dut._log.info("Start 4-bit Comparator Test")

   
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

   
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)

   
    for a in range(16):
        for b in range(16):
            dut.ui_in.value = (b << 4) | a
            await ClockCycles(dut.clk, 1)

            eq = 1 if a == b else 0
            gt = 1 if a > b else 0
            lt = 1 if a < b else 0
            expected_out = (lt << 2) | (gt << 1) | eq

            assert int(dut.uo_out.value) == expected_out, (
                f"Failed for A={a}, B={b}: expected {expected_out:03b}, got {int(dut.uo_out.value):03b}"
            )

    dut._log.info("All 256 test cases passed successfully!")
