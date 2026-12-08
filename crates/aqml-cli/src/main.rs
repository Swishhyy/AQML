use aqml_core::{default_threads, ComputeMode};
use std::{env, process::ExitCode};

fn run() -> Result<(), String> {
    let mut args = env::args().skip(1);
    match args.next().as_deref() {
        Some("info") if args.next().is_none() => {
            let mode = env::var("AQML_COMPUTE").unwrap_or_else(|_| "cpu".into());
            let mode = mode.parse::<ComputeMode>()?;
            let threads = match env::var("AQML_THREADS") {
                Ok(value) => value
                    .parse::<usize>()
                    .map_err(|_| "invalid thread count")?,
                Err(env::VarError::NotPresent) => default_threads(),
                Err(_) => return Err("invalid thread count".into()),
            };
            if threads == 0 {
                return Err("thread count must be positive".into());
            }
            println!("AQML {}", env!("CARGO_PKG_VERSION"));
            println!("Requested compute mode: {mode}");
            println!("CPU thread budget: {threads}");
            println!("GPU acceleration: not implemented");
            Ok(())
        }
        None | Some("--help") | Some("-h") => {
            println!("Usage: aqml info");
            Ok(())
        }
        Some(_) => Err("unknown command; use aqml --help".into()),
    }
}

fn main() -> ExitCode {
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!("aqml: {error}");
            ExitCode::FAILURE
        }
    }
}
