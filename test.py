from pathlib import Path

from osu_tools import OsuCalculator


def test_calculator():
    result = OsuCalculator().calculate(
        file_path=str(Path(__file__).with_name("test.osu")),
        mode=0,
        mods=["HD", "DT"],
        acc=98.0,
    )
    assert result.is_success, result.error
    assert result.stars > 0
    assert result.pp > 0
    assert result.max_combo > 0
    print(f"{result.stars:.2f} stars, {result.pp:.2f} pp, {result.max_combo}x")


if __name__ == "__main__":
    test_calculator()

