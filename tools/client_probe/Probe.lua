-- Calls each function with no arguments, but only when that is harmless: it needs an argument (so it stops with a
-- usage error) or it only reads something. Everything else is only looked up. Results go to APIProbeDB.
local _, NS = ...
local DB, current
local CHUNK = 600
local issecret = issecretvalue or function() return false end
local function say(t) DEFAULT_CHAT_FRAME:AddMessage("|cff66ccffAPIProbe:|r " .. t) end

local function isLocal()
	local ok, portal = pcall(C_CVar.GetCVar, "portal")
	return ok and type(portal) == "string" and portal:lower():find("trinity", 1, true) ~= nil
end

local function lookup(name)
	local ns, leaf = name:match("^(.-)%.(.+)$")
	local ok, v = pcall(function()
		if ns then local t = _G[ns]; return type(t) == "table" and t[leaf] or nil end
		return _G[name]
	end)
	if ok then return v end
end

-- "e:text" = Lua error, "o:n" = returned n values, "s:n:list" = some returned values are secret
local function summarize(ok, ...)
	if not ok then
		local e = ...
		if issecret(e) then return "e:<secret>" end
		return "e:" .. tostring(e):gsub("[\r\n]+", " "):sub(1, 220)
	end
	local n, s = select("#", ...), {}
	for i = 1, n do
		local v = select(i, ...)
		if issecret(v) then s[#s + 1] = i end
	end
	if #s > 0 then return "s:" .. n .. ":" .. table.concat(s, ",") end
	return "o:" .. n
end

local watch = CreateFrame("Frame")
local WATCHED = { "ADDON_ACTION_FORBIDDEN", "ADDON_ACTION_BLOCKED" }
local function watchBlocks()
	for _, e in ipairs(WATCHED) do -- the default popup would cover the screen
		for _, f in ipairs({ GetFramesRegisteredForEvent(e) }) do pcall(f.UnregisterEvent, f, e) end
		watch:RegisterEvent(e)
	end
end
watch:SetScript("OnEvent", function(_, event, addon, func)
	if issecret(func) then func = "<secret>" end
	DB.blocked[#DB.blocked + 1] = event .. "|" .. tostring(addon) .. "|" .. tostring(func) .. "|" .. tostring(current)
end)

local function lines(text)
	local t = {}
	for l in text:gmatch("[^\n]+") do t[#t + 1] = l end
	return t
end

local function batch(list, size, step, done)
	local i = 1
	local function go()
		for _ = 1, size do
			if i > #list then current = nil; return done() end
			step(list[i]); i = i + 1
		end
		C_Timer.After(0, go)
	end
	go()
end

local parsed = {}
for _, l in ipairs(lines(NS.functions)) do
	local n, m, u = l:match("^(.-)|(.)|(%d+)$")
	parsed[#parsed + 1] = { n, m, tonumber(u) }
end

local function unitPass(key, done)
	local out = {}
	DB[key] = out
	batch(parsed, 200, function(p)
		if p[3] == 0 then return end
		local f = lookup(p[1])
		if type(f) ~= "function" then return end
		for _, u in ipairs({ "player", "target" }) do
			current = p[1] .. "(" .. u .. ")"
			if p[3] == 1 then out[current] = summarize(pcall(f, u)) else out[current] = summarize(pcall(f, u, "player")) end
		end
	end, done)
end

local function eventPass(done)
	local frame = CreateFrame("Frame")
	batch(lines(NS.events), 200, function(e)
		current = "event:" .. e
		local _, valid = pcall(C_EventUtils.IsEventValid, e)
		local _, cb = pcall(C_EventUtils.IsCallbackEvent, e)
		local ok, r = pcall(frame.RegisterEvent, frame, e)
		local ok2, on = pcall(frame.IsEventRegistered, frame, e)
		pcall(frame.UnregisterEvent, frame, e)
		DB.events[e] = table.concat({ tostring(valid), tostring(cb), ok and tostring(r) or "error: " .. tostring(r):sub(1, 160),
			tostring(ok2 and on) }, "|")
		if cb == true then
			local cok, cerr = pcall(frame.RegisterEventCallback, frame, e, function() end)
			DB.callbacks[e] = cok and "ok:" .. tostring(cerr) or "error: " .. tostring(cerr):sub(1, 160)
		end
	end, function() frame:UnregisterAllEvents(); done() end)
end

local function identity()
	local t = {}
	DB.identity = t
	for _, n in ipairs({ "GetRealmName", "GetNormalizedRealmName", "GetRealmID" }) do
		local f = lookup(n)
		if f then local ok, v = pcall(f); t[n] = ok and not issecret(v) and type(v) .. ":" .. tostring(v) or "error or secret" end
	end
	local ok, g = pcall(UnitGUID, "player")
	t.playerGUIDsecret = ok and issecret(g)
	t.build = table.concat({ tostringall(GetBuildInfo()) }, " ")
end

local running
local function run()
	if running then return end
	if not isLocal() then return say("this is not the local test server, so nothing was tested.") end
	running = true
	APIProbeDB = APIProbeDB or { functions = {}, events = {}, callbacks = {}, blocked = {}, next = 1 }
	DB = APIProbeDB
	if DB.finished then DB.finished = nil; DB.next = #parsed + 1 end
	watchBlocks()
	identity()
	local part = {}
	for i = DB.next, math.min(DB.next + CHUNK - 1, #parsed) do part[#part + 1] = parsed[i] end
	say("testing from " .. DB.next .. " of " .. #parsed .. "...")
	batch(part, 50, function(p)
		local n, m = p[1], p[2]
		local f = lookup(n)
		if type(f) ~= "function" then DB.functions[n] = "absent:" .. type(f); return end
		if m == "S" then DB.functions[n] = "present"; return end
		current = n
		DB.functions[n] = m .. summarize(pcall(f))
	end, function()
		DB.next = DB.next + #part
		if DB.next <= #parsed then
			running = nil
			return say("PART DONE, " .. (#parsed - DB.next + 1) .. " left. Type /reload.")
		end
		say("functions done, testing events...")
		eventPass(function()
			DB.idleLockdown = InCombatLockdown()
			unitPass("idle", function()
				DB.finished = true
				running = nil
				say("DONE. " .. #DB.blocked .. " blocked calls. Start a fight for the combat pass, then /reload.")
			end)
		end)
	end)
end

local start = CreateFrame("Frame")
start:RegisterEvent("PLAYER_REGEN_DISABLED")
start:SetScript("OnEvent", function()
	DB = DB or APIProbeDB
	if not DB or not DB.finished or running then return end
	running = true
	watchBlocks() -- a /reload since the first pass dropped it
	say("combat pass...")
	C_Timer.After(1, function()
		DB.combatLockdown = InCombatLockdown()
		unitPass("combat", function() running = nil; DB.combatEnd = InCombatLockdown(); say("COMBAT PASS DONE.") end)
	end)
end)

local auto = CreateFrame("Frame") -- runs by itself once after login; /apiprobe repeats it
auto:RegisterEvent("PLAYER_ENTERING_WORLD")
auto:SetScript("OnEvent", function(self)
	self:UnregisterAllEvents()
	if not (APIProbeDB and APIProbeDB.finished) then C_Timer.After(10, run) end
end)

SLASH_APIPROBE1 = "/apiprobe"
SlashCmdList.APIPROBE = run
