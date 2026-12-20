-- Studded winter tyre grip and noise.
-- BeamNG tyres have one friction multiplier for every surface, so this swaps the
-- multiplier per wheel according to what that wheel is standing on: studs bite
-- ice and packed snow, but give up grip and get loud on bare tarmac.
-- One instance per axle; each is loaded by its own tyre part.
local M = {}
M.type = "auxiliary"

-- contact material id (art/groundmodels.json "collisiontype") -> surface group
local surfaceOf = {
  [21] = "ice", [22] = "snow", [18] = "slush", -- 18 covers MUD and SLUSH
  [11] = "wet",
  [10] = "dry", [2] = "dry", [6] = "dry", [13] = "dry", [29] = "dry", [30] = "dry",
}
local rubberID = 4

local grip = {}       -- surface -> {static, sliding}
local noise = {}      -- surface -> tireSoundVolumeCoef
local axle = "F"
local myWheels = {}
local surfaces = {}   -- wheel index -> current surface group

local function apply(wd, surface)
  local g = grip[surface] or grip.other
  for _, cid in pairs(wd.treadNodes or {}) do
    local node = v.data.nodes[cid]
    local static = type(node.frictionCoef) == "number" and node.frictionCoef or 1
    local sliding = type(node.slidingFrictionCoef) == "number" and node.slidingFrictionCoef or static
    obj:setNodeFrictionSlidingCoefs(cid, static * g[1], sliding * g[2])
  end
end

local function updateGFX()
  for i, wd in pairs(myWheels) do
    -- a burst tyre has its own friction, set by beamstate: leave it alone
    if not wd.isTireDeflated and not wd.isBroken then
      local mat = wd.contactMaterialID1
      if mat == rubberID then mat = wd.contactMaterialID2 end
      if mat and mat >= 0 then -- airborne: keep the last surface
        local surface = surfaceOf[mat] or "other"
        if surface ~= surfaces[i] then
          surfaces[i] = surface
          apply(wd, surface)
        end
      end
      local vol = noise[surfaces[i]] or noise.other
      if wd.tireSoundVolumeCoef and wd.tireSoundVolumeCoef > 0 and wd.tireSoundVolumeCoef ~= vol then
        wd.tireSoundVolumeCoef = vol
      end
    end
  end
end

local function reset()
  surfaces = {}
end

local function init(jbeamData)
  axle = jbeamData.axle or axle
  for _, s in ipairs({"ice", "snow", "slush", "wet", "dry", "other"}) do
    grip[s] = {jbeamData[s .. "Static"] or 1, jbeamData[s .. "Sliding"] or 1}
    noise[s] = jbeamData[s .. "Noise"] or 1.4
  end
  myWheels = {}
  for i, wd in pairs(wheels.wheels) do
    if wd.name:sub(1, 1) == axle then myWheels[i] = wd end
  end
  reset()
end

M.init = init
M.reset = reset
M.updateGFX = updateGFX
M.getSurfaces = function() return surfaces end
return M
