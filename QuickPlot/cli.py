import argparse
import yaml
from .plotting import plot_histograms
from .styles import set_hep_style


def parse_hist_arg(arg):
    """Parse hist spec like file.root:histname:Label"""
    parts = arg.split(":")
    if len(parts) < 3:
        raise ValueError(f"Invalid histogram spec: {arg}, expected file:hist:label")
    return parts[0], parts[1], ":".join(parts[2:])

def run_single_plot(cfg):
    nominal = parse_hist_arg(cfg["nominal"])
    variations = [parse_hist_arg(v) for v in cfg.get("variations", [])]

    plot_histograms(
        nominal,
        variations,
        output=cfg["output"],
        xlabel=cfg.get("xlabel", "Observable"),
        ylabel=cfg.get("ylabel", "Events"),
        lumi=cfg.get("lumi"),
        xsec=cfg.get("xsec"),
        scale_nominal=cfg.get("scale_nominal"),
        scale_variations=cfg.get("scale_variations")
        
    )


def main():
    parser = argparse.ArgumentParser(description="Quick HEP plotting tool.")
    parser.add_argument("--nominal", required=True, help="file.root:hist:Label")
    parser.add_argument("--variation", action="append", default=[], help="file.root:hist:Label")
    parser.add_argument("--output", required=True, help="Output filename (png/pdf)")
    parser.add_argument("--xlabel", default="Observable")
    parser.add_argument("--ylabel", default="Events")
    parser.add_argument("--config", help="YAML file with multiple plots")


    args = parser.parse_args()
    set_hep_style()

    if args.config:
        with open(args.config) as f:
            config = yaml.safe_load(f)
        for plot_cfg in config.get("plots",[]):
            run_single_plot(plot_cfg)
    else:
        if not args.nominal or not args.output:
            parser.error("Either --config or (--nominal and --output) must be specified.")
        nominal = parse_hist_arg(args.nominal)
        variations = [parse_hist_arg(v) for v in args.variation]

        plot_histograms(nominal, variations, args.output, xlabel=args.xlabel, ylabel=args.ylabel)
