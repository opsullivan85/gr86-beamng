-- GR86 (ZN8) Active Sound Control approximation + cabin road noise.
-- The real car plays engine sound through the cabin speakers, rising with rpm
-- and throttle and getting clearly louder past ~4,000 rpm. Here that is a
-- gain offset on the engine and exhaust sounds, plus louder tyre roll noise.
local M = {}
M.type = "auxiliary"

local min, max, abs = math.min, math.max, math.abs
local avToRPM = 9.549296596425384

local engine
local startRPM, fullRPM = 4000, 7000
local engineBoost, exhaustBoost = 5, 4   -- dB added at full boost
local throttleFloor = 0.35               -- share of boost at closed throttle
local tireCoef = 1.4
local current, sent, timer = 0, -1, 0
local tiresSet = false

local function applyGain(frac)
  local cfg = engine.soundConfiguration
  if not cfg then return false end
  local ok = false
  if engine.engineSoundID and cfg.engine and cfg.engine.params and cfg.engine.params.base_gain then
    cfg.engine.params.gainOffset = frac * engineBoost
    engine:setEngineSoundParameterList(engine.engineSoundID, cfg.engine.params, "engine")
    ok = true
  end
  if engine.engineSoundIDExhaust and cfg.exhaust and cfg.exhaust.params and cfg.exhaust.params.base_gain then
    cfg.exhaust.params.gainOffset = frac * exhaustBoost
    engine:setEngineSoundParameterList(engine.engineSoundIDExhaust, cfg.exhaust.params, "exhaust")
    ok = true
  end
  return ok
end

local function setTires()
  for _, wd in pairs(wheels.wheels) do
    if wd.tireSoundVolumeCoef and wd.tireSoundVolumeCoef > 0 then
      wd.tireSoundVolumeCoef = tireCoef
    end
  end
  tiresSet = true
end

local function updateGFX(dt)
  if not tiresSet then setTires() end
  engine = engine or powertrain.getDevice("mainEngine")
  if not engine then return end

  local rpm = abs(engine.outputAV1 or 0) * avToRPM
  local x = max(0, min(1, (rpm - startRPM) / (fullRPM - startRPM)))
  x = x * x * (3 - 2 * x)
  local thr = electrics.values.throttle or 0
  local target = x * (throttleFloor + (1 - throttleFloor) * thr)
  current = current + (target - current) * min(1, dt * 8)

  timer = timer + dt
  if timer >= 0.05 and abs(current - sent) > 0.02 then
    timer = 0
    if applyGain(current) then sent = current end
  end
  M.boost = current
end

local function reset()
  sent, current, timer = -1, 0, 0
  tiresSet = false
end

local function init(jbeamData)
  startRPM = jbeamData.startRPM or startRPM
  fullRPM = jbeamData.fullRPM or fullRPM
  engineBoost = jbeamData.engineBoost or engineBoost
  exhaustBoost = jbeamData.exhaustBoost or exhaustBoost
  throttleFloor = jbeamData.throttleFloor or throttleFloor
  tireCoef = jbeamData.tireSoundVolumeCoef or tireCoef
  engine = nil
  reset()
end

M.init = init
M.reset = reset
M.updateGFX = updateGFX
return M
