//! Shared compute configuration and validation.

use std::{fmt, str::FromStr};

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ComputeMode {
    Cpu,
    Gpu,
    Hybrid,
}

impl FromStr for ComputeMode {
    type Err = &'static str;

    fn from_str(value: &str) -> Result<Self, Self::Err> {
        match value {
            "cpu" => Ok(Self::Cpu),
            "gpu" => Ok(Self::Gpu),
            "hybrid" => Ok(Self::Hybrid),
            _ => Err("compute mode must be cpu, gpu, or hybrid"),
        }
    }
}

impl fmt::Display for ComputeMode {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(match self {
            Self::Cpu => "cpu",
            Self::Gpu => "gpu",
            Self::Hybrid => "hybrid",
        })
    }
}

pub fn default_threads() -> usize {
    std::thread::available_parallelism().map_or(1, |n| n.get())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn compute_modes_round_trip() {
        for name in ["cpu", "gpu", "hybrid"] {
            assert_eq!(name.parse::<ComputeMode>().unwrap().to_string(), name);
        }
        assert!("unknown".parse::<ComputeMode>().is_err());
        assert!(default_threads() > 0);
    }
}
